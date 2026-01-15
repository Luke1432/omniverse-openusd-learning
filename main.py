from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("scene.usda")
UsdGeom.Xform.Define(stage, "/World")

sphere1 = UsdGeom.Sphere.Define(stage, "/World/Sphere1")
sphere1.GetRadiusAttr().Set(1.0)

sphere2 = UsdGeom.Sphere.Define(stage, "/World/Sphere2")
sphere2.GetRadiusAttr().Set(0.5)
sphere2.AddTranslateOp().Set((2, 0, 0))

stage.GetRootLayer().Save()
print("Wrote scene.usda")
