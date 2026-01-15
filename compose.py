from pxr import Usd, UsdGeom

stage = Usd.Stage.CreateNew("composed.usda")
UsdGeom.Xform.Define(stage, "/World")

ref = UsdGeom.Xform.Define(stage, "/World/ReferencedSphere")
ref.GetPrim().GetReferences().AddReference("base_sphere.usda", "/Root/BaseSphere")

ref.AddTranslateOp().Set((-2, 0, 0))

stage.GetRootLayer().Save()
print("Wrote composed.usda")
