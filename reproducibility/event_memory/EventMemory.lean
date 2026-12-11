import UADSphericalDNE

namespace UAD.EventMemory

-- Each Bool represents a symbol. Prediction has already been decoded using the routing rule.
def perturb (value edit : Bool) : Bool := xor value edit

def savedReport (w noise : Bool) : Bool := xor w noise

def liveReport (w noise edit : Bool) : Bool := xor (perturb w edit) noise

theorem sham_same (w noise : Bool) : savedReport w noise = liveReport w noise false := by
  cases w <;> cases noise <;> decide

theorem genuine_flip_disagrees (w noise : Bool) :
    savedReport w noise ≠ liveReport w noise true := by
  cases w <;> cases noise <;> decide

-- Marginals alone can miss joint error because original access is shared between the tasks.
theorem shared_access_excess (a p q : ℝ) :
    (1-a)*((1-p)*(1-q))-((1-a)*(1-p))*((1-a)*(1-q)) =
      a*(1-a)*(1-p)*(1-q) := by ring

-- If t respects both upper marginal bounds, disagreement dominates the marginal gap.
theorem discordance_bound (p q t : ℝ) (hp : t ≤ p) (hq : t ≤ q) :
    |p-q| ≤ p+q-2*t := by
  apply abs_le.mpr
  constructor <;> linarith

#print axioms sham_same
#print axioms genuine_flip_disagrees
#print axioms shared_access_excess
#print axioms discordance_bound
end UAD.EventMemory
