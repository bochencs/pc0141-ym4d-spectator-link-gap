prelude
import Init.Data.Nat.Basic

namespace Phase2

structure Constants where
  unit : Nat
  dimNum : Nat
  dimDen : Nat
  selfMilli : Nat
  mixedMilli : Nat
  factorMilli : Nat
  slabSelf48 : Nat
  square48 : Nat

def two : Constants := ⟨4,3,4,6000,1000,578,0,16⟩
def three : Constants := ⟨9,8,9,15588,1174,662,72,21⟩
def uniform : Constants := ⟨1,15,16,25500,2250,708,72,24⟩

def test (data : Constants) (num den : Nat) (slab : Bool) : Bool :=
  let base := den * data.unit
  let top := num * data.dimDen
  let bot := base * data.dimNum
  if slab then
    let loss := data.slabSelf48*1000*bot^2 + 48*180*data.mixedMilli*top*bot +
      data.square48*1000*(6*bot^2+60*top^2)
    decide (12*num*48000*bot^3 + 2*num*top*loss < base*48000*bot^3)
  else
    let loss := 9000*(data.selfMilli*bot^2+540*data.mixedMilli*top*bot) +
      (2000+data.factorMilli)^2*(27*bot^2+36*top*bot+126*top^2)
    decide (2*num*top*loss < base*9000000*bot^3)

def bracket (data : Constants) (num : Nat) (slab : Bool) : Bool :=
  test data num (10^52) slab && !(test data (num+1) (10^52) slab)

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

theorem endpoints :
    (bracket two 2758869239174439112838758354194188964294874307497330 false &&
     bracket two 2638056636637641808019756128436632562258136717042161 true &&
     bracket three 6329254457977476788559700654386492722437492151464850 false &&
     bracket three 5994646226099826607191564705127859407299599872994102 true &&
     bracket uniform 604707271202953620351951045600882826005288174698937 false &&
     bracket uniform 619320861162524788374579752865918200886846756015632 true) = true := by decide

theorem comparisons :
    (test uniform 6047 100000 true && test uniform 6047 100000 false &&
     !(test two 345 1000 false) && !(test three 760 1000 false) &&
     !(test uniform 65 1000 false)) = true ∧
    4540 < 6047 ∧ 100000 < 6047*48 ∧ 100000*1000000 < 6047*28840002 := by decide

theorem diagonal : 1000000 ≤ 3*578^2 ∧ 7*1000000 ≤ 16*662^2 ∧
    1000000 ≤ 2*708^2 := by decide

theorem young (small large : Nat) (order : small ≤ large) :
    small*large + large*small ≤ small*small + large*large := by
  have bound := Nat.mul_le_mul_right (large-small) order
  rw [Nat.mul_sub, Nat.mul_sub] at bound
  have step := Nat.le_trans (Nat.le_of_eq (Nat.add_sub_of_le (Nat.mul_le_mul_left small order)).symm)
    (Nat.add_le_add_left bound (small*small))
  exact Nat.le_trans (Nat.add_le_add_right step (large*small))
    (Nat.le_of_eq ((Nat.add_assoc _ _ _).trans
      (congrArg (Nat.add (small*small)) (Nat.sub_add_cancel (Nat.mul_le_mul_left large order)))))

theorem weighted (gap cost reserve : Nat) (strict : cost < gap)
    (split : gap = cost + reserve) : 0 < reserve := by
  rw [split] at strict
  exact Nat.le_of_add_le_add_left (a := cost) (b := 1) strict

#print axioms endpoints
#print axioms comparisons
#print axioms diagonal
#print axioms young
#print axioms weighted
end Phase2
