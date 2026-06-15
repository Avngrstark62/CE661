import sys
import vtk


# Linearly interpolate the contour intersection point on an edge
def interpolate_point(p1, v1, p2, v2, isovalue):
    t = (isovalue - v1) / (v2 - v1)

    x = p1[0] + t * (p2[0] - p1[0])
    y = p1[1] + t * (p2[1] - p1[1])
    z = p1[2] + t * (p2[2] - p1[2])

    return (x, y, z)


# Check whether the isocontour crosses an edge
def edge_crosses(v1, v2, isovalue):
    return (v1 < isovalue and v2 > isovalue) or \
           (v1 > isovalue and v2 < isovalue)


# Add a contour segment to the output polydata
def add_segment(pt1, pt2, vtk_points, vtk_lines):
    id1 = vtk_points.InsertNextPoint(pt1)
    id2 = vtk_points.InsertNextPoint(pt2)

    line = vtk.vtkLine()
    line.GetPointIds().SetId(0, id1)
    line.GetPointIds().SetId(1, id2)

    vtk_lines.InsertNextCell(line)


# Extract isocontour segments from the 2D image data
def extract_isocontour(image_data, isovalue):
    dims = image_data.GetDimensions()
    nx, ny = dims[0], dims[1]

    # Scalar values stored at grid points
    scalars = image_data.GetPointData().GetScalars()

    vtk_points = vtk.vtkPoints()
    vtk_lines = vtk.vtkCellArray()

    # Traverse all cells in the uniform grid
    for j in range(ny - 1):
        for i in range(nx - 1):

            # Counterclockwise ordering:
            #
            # p3 ---- p2
            # |        |
            # |        |
            # p0 ---- p1

            p0_id = j * nx + i
            p1_id = j * nx + (i + 1)
            p2_id = (j + 1) * nx + (i + 1)
            p3_id = (j + 1) * nx + i

            p0 = image_data.GetPoint(p0_id)
            p1 = image_data.GetPoint(p1_id)
            p2 = image_data.GetPoint(p2_id)
            p3 = image_data.GetPoint(p3_id)

            s0 = scalars.GetTuple1(p0_id)
            s1 = scalars.GetTuple1(p1_id)
            s2 = scalars.GetTuple1(p2_id)
            s3 = scalars.GetTuple1(p3_id)

            # Traverse edges starting from the bottom edge
            edges = [
                (p0, s0, p1, s1),  # bottom
                (p1, s1, p2, s2),  # right
                (p2, s2, p3, s3),  # top
                (p3, s3, p0, s0),  # left
            ]

            pending_point = None

            # Find contour-edge intersections for the current cell
            for pa, va, pb, vb in edges:

                if edge_crosses(va, vb, isovalue):

                    point = interpolate_point(
                        pa,
                        va,
                        pb,
                        vb,
                        isovalue
                    )

                    if pending_point is None:
                        pending_point = point

                    else:
                        add_segment(
                            pending_point,
                            point,
                            vtk_points,
                            vtk_lines
                        )

                        pending_point = None

    # Create output polydata containing contour segments
    polydata = vtk.vtkPolyData()
    polydata.SetPoints(vtk_points)
    polydata.SetLines(vtk_lines)

    return polydata


# Read command line arguments
if len(sys.argv) != 3:
    print("Usage:")
    print("python contour.py input.vti isovalue")
    sys.exit(1)

input_file = sys.argv[1]
isovalue = float(sys.argv[2])

# Load input VTK image data
reader = vtk.vtkXMLImageDataReader()
reader.SetFileName(input_file)
reader.Update()

image_data = reader.GetOutput()

# Extract contour for the specified isovalue
polydata = extract_isocontour(image_data, isovalue)

output_file = f"result_for_{isovalue}.vtp"

# Write contour as VTK PolyData
writer = vtk.vtkXMLPolyDataWriter()
writer.SetFileName(output_file)
writer.SetInputData(polydata)
writer.Write()

# Print basic output information
print("Output written to:", output_file)
print("Points:", polydata.GetNumberOfPoints())
print("Lines:", polydata.GetNumberOfLines())
