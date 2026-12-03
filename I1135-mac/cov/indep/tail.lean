
open Lean in
#eval show CoreM Unit from do
  let env ← getEnv
  let mut out : Array String := #[]
  for (n, ci) in env.constants.map₂.toList do
    if let .thmInfo _ := ci then
      unless n.isInternalDetail do
        let r ← findDeclarationRanges? n
        out := out.push s!"DECL {n.toString (escape := false)} {(r.map (·.range.pos.line)).getD 0}"
  IO.println (String.intercalate "\n" (out.qsort (· < ·)).toList)
