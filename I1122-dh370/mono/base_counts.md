mono items in base_mono.gz: 214486 items, 243111 copies; multidouble's own functions: 9306 items, 12514 copies

| crate of the item's path | items | copies |
|---|---:|---:|
| std | 115232 | 133093 |
| rayon | 30274 | 34092 |
| rayon_core | 22670 | 22675 |
| multishoot | 15502 | 18272 |
| multidouble | 8804 | 11877 |
| model | 10165 | 10536 |
| closure | 3000 | 3022 |
| field | 2564 | 2590 |
| pyo3 | 1239 | 1319 |
| ? | 960 | 1208 |

| multidouble type in the signature | items | copies |
|---|---:|---:|
| Avx2 | 126641 | 148060 |
| Dtn | 25964 | 29414 |
| Jet | 19926 | 23976 |
| Fun | 19854 | 22446 |
| DV | 13652 | 15905 |
| OJet | 8488 | 10369 |
| DDLu | 9189 | 10270 |
| Du | 7878 | 9392 |
| Fu | 7399 | 8283 |
| OV | 4683 | 5464 |
| Dc | 3757 | 4525 |
| Oun | 3857 | 4524 |
| QV | 3454 | 4054 |
| QJet | 3081 | 3789 |
| OD | 3413 | 3751 |
| QD | 3098 | 3355 |
| Relaxed | 2520 | 2667 |
| ODotAcc | 2168 | 2432 |
| Lane | 1180 | 2048 |
| Qu | 1711 | 2007 |

| backend in the signature | copies |
|---|---:|
| Avx2 | 148060 |

| multidouble function (generics removed), top 40 by copies | items | copies | types (items) |
|---|---:|---:|---|
| `multidouble::field::cs_w_into::` | 1792 | 1792 | Avx2 1792, Dtn 360, Jet 360, Fun 270 |
| `multidouble::field::cs_w_lane_into::` | 1433 | 1433 | Avx2 1433, Jet 405, Du 159, DV 159 |
| `multidouble::field::cs_il_into::` | 840 | 840 | Avx2 840, Dtn 420, Fun 315, Fu 105 |
| `multidouble::field::cs_lane_into::` | 241 | 375 | Avx2 241, Dtn 60, Fun 45, Jet 45 |
| `multidouble::field::cs_range_into::` | 241 | 275 | Avx2 241, Dtn 60, Fun 45, Jet 45 |
| `multidouble::field::TangentTail::done::` | 233 | 233 | TangentTail 233, Avx2 233, Dtn 60, Fun 45 |
| `multidouble::linalg::DDLu as multidouble::field::FieldSolve::solve_lanes_jet::` | 216 | 216 | FieldSolve 216, Avx2 216, DDLu 216, Dtn 60 |
| `multidouble::dual::Dtn as std::array::SpecArrayClone::clone::` | 60 | 180 | Avx2 60, Dtn 60 |
| `multidouble::dual::Dtn as std::array::SpecArrayClone::clone::::{closure#0}` | 60 | 180 | Avx2 60, Dtn 60 |
| `multidouble::field::DMat::::apply_dd::` | 121 | 180 | DMat 121, Avx2 121, Jet 45, Dc 15 |
| `multidouble::dual::Fun as std::array::SpecArrayClone::clone::` | 45 | 135 | Fun 45, Avx2 45 |
| `multidouble::dual::Fun as std::array::SpecArrayClone::clone::::{closure#0}` | 45 | 135 | Fun 45, Avx2 45 |
| `multidouble::jet::Jet as std::array::SpecArrayClone::clone::` | 45 | 135 | Jet 45, Avx2 45 |
| `multidouble::jet::Jet as std::array::SpecArrayClone::clone::::{closure#0}` | 45 | 135 | Jet 45, Avx2 45 |
| `multidouble::field::cs_range_into::::{closure#0}` | 120 | 120 | Avx2 120, Dtn 60, Fun 45, Fu 15 |
| `multidouble::dual::Dtn as multidouble::field::MatLane::dmat_apply::` | 60 | 60 | MatLane 60, Avx2 60, Dtn 60 |
| `multidouble::dual::Dtn as multidouble::field::MatLane::dmat_apply::::{closure#0}` | 60 | 60 | MatLane 60, Avx2 60, Dtn 60 |
| `std::iter::Map as rayon::iter::plumbing::Folder::consume_iter::some::{closure#0}}, fn(std::option::Option) -> ` | 30 | 60 | DDLu 30 |
| `multidouble::v8::::vectorize::` | 22 | 58 | Simd 22, Avx2 22, OV 8, ODotAcc 5 |
| `multidouble::linalg::DDLu as multidouble::field::FieldSolve::solve_lanes_refine::` | 54 | 54 | Avx2 54, DDLu 54, FieldSolve 54, OV 36 |
| `multidouble::v8::::hot::` | 13 | 53 | Simd 13, Avx2 13, QV 5, QDotAcc 4 |
| `multidouble::jet::OJet as multidouble::dual::Lane::zero` | 8 | 48 | OJet 8, Lane 8, Avx2 8 |
| `multidouble::linalg::DDLu as multidouble::field::FieldSolve::solve_lanes_refine_t::` | 46 | 46 | FieldSolve 46, Avx2 46, DDLu 46, Oun 8 |
| `multidouble::linalg::DDLu as multidouble::field::FieldSolve::solve_lanes_refine_t::::{closure#0}::{closure#0}` | 46 | 46 | FieldSolve 46, Avx2 46, DDLu 46, Oun 8 |
| `std::iter::Map as multidouble::field::FieldSolve::solve_lanes_refine_t::{closure#0}::{closure#0}} as std::iter` | 46 | 46 | DV 46, Avx2 46, DDLu 46, FieldSolve 46 |
| `std::iter::Map as multidouble::field::FieldSolve::solve_lanes_refine_t::{closure#0}::{closure#0}} as std::iter` | 46 | 46 | DV 46, Avx2 46, DDLu 46, FieldSolve 46 |
| `std::iter::Map as multidouble::field::FieldSolve::solve_lanes_refine_t::{closure#0}::{closure#0}} as std::iter` | 46 | 46 | FieldSolve 46, Avx2 46, DDLu 46, Oun 8 |
| `multidouble::dual::Dc as std::array::SpecArrayClone::clone::` | 15 | 45 | Dc 15, Avx2 15 |
| `multidouble::dual::Dc as std::array::SpecArrayClone::clone::::{closure#0}` | 15 | 45 | Dc 15, Avx2 15 |
| `multidouble::dual::Du as std::array::SpecArrayClone::clone::` | 15 | 45 | Du 15, Avx2 15 |
| `multidouble::dual::Du as std::array::SpecArrayClone::clone::::{closure#0}` | 15 | 45 | Du 15, Avx2 15 |
| `multidouble::dual::Fu as std::array::SpecArrayClone::clone::` | 15 | 45 | Fu 15, Avx2 15 |
| `multidouble::dual::Fu as std::array::SpecArrayClone::clone::::{closure#0}` | 15 | 45 | Fu 15, Avx2 15 |
| `multidouble::dual::Fun as multidouble::field::MatLane::dmat_apply::` | 45 | 45 | Fun 45, MatLane 45, Avx2 45 |
| `multidouble::dual::Fun as multidouble::field::MatLane::dmat_apply::::{closure#0}` | 45 | 45 | Fun 45, MatLane 45, Avx2 45 |
| `multidouble::dv::DV as std::array::SpecArrayClone::clone::` | 15 | 45 | Avx2 15, DV 15 |
| `multidouble::dv::DV as std::array::SpecArrayClone::clone::::{closure#0}` | 15 | 45 | Avx2 15, DV 15 |
| `multidouble::jet::Jet as multidouble::field::MatLane::dmat_apply::` | 45 | 45 | Jet 45, MatLane 45, Avx2 45 |
| `multidouble::linalg::StaircaseLu::factor_control::` | 45 | 45 | StaircaseLu 45, Avx2 45, Dtn 15, Fu 15 |
| `multidouble::linalg::StaircaseLu::factor_control::::{closure#0}` | 45 | 45 | StaircaseLu 45, Avx2 45, Dtn 15, Fu 15 |
