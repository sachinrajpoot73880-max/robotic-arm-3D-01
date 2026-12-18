import pyvista as pv
plotter = pv.Plotter()
base = pv.Cylinder(center = (0, 0, 0), radius = 0.5, height = 0.3)
arm = pv.Cylinder(center = (0, 0, 1), radius = 0.12, height = 1.5)
join = pv.Sphere(radius = 0.22, center = (0, 0, 1.8))
tool = pv.Cone(center = (0, 0, 2.5), direction = (0, 0, 1))
for part in [base, arm, join, tool]:
    plotter.add_mesh(part, show_edges = True)
plotter.add_axes()
plotter.show()    

