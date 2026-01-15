from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("base_sphere.usda")
UsdGeom.Xform.Define(stage, "/Root")

sphere = UsdGeom.Sphere.Define(stage, "/Root/BaseSphere")
sphere.GetRadiusAttr().Set(0.5)

stage.GetRootLayer().Save()
print("Wrote base_sphere.usda")
