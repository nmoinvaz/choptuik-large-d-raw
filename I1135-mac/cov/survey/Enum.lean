import DSS

open Lean in
#eval show CoreM Unit from do
  let env ← getEnv
  let mut rows : Array String := #[]
  for i in [0:env.header.moduleNames.size] do
    let m := env.header.moduleNames[i]!
    unless (`DSS).isPrefixOf m do continue
    for n in env.header.moduleData[i]!.constNames do
      let some ci := env.find? n | continue
      let kind := match ci with
        | .thmInfo _ => "thm" | .defnInfo _ => "def" | .axiomInfo _ => "AXIOM" | .opaqueInfo _ => "opaque"
        | _ => "other"
      let rng ← findDeclarationRanges? n
      let proj := env.isProjectionFn n
      let inst := Meta.isInstanceCore env n
      rows := rows.push s!"{m} {n} {kind} {rng.isSome} {n.isInternalDetail} {isPrivateName n} {proj} {inst}"
  IO.println (String.intercalate "\n" rows.toList)
