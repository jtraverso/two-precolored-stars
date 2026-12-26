import Std

/- Finite arithmetic of the single-path table. The main proof uses
   the independent four-profile certificates. -/
namespace TwoStars.SinglePath
set_option maxHeartbeats 12000000
set_option maxRecDepth 12000

abbrev Word := List Nat
def colors : Word := [0,1,2,3]
def insertKey (n : Nat) : Word → Word
  | [] => [n]
  | x::xs => if n ≤ x then n::x::xs else x::insertKey n xs

def sort (w : Word) := w.foldr insertKey []
def atPos (w : Word) (i : Nat) := w[i]?.getD 9

-- Sorting the three ordered pairs implements a simultaneous index change.
def key (w : Word) :=
  let pairs := [0,1,2].map fun i => 4 * atPos w i + atPos w (i+3)
  sort pairs ++ sort ((w.drop 6).take 3) ++ sort (w.drop 9)

def flip (w : Word) :=
  (w.drop 3).take 3 ++ w.take 3 ++ w.drop 9 ++ (w.drop 6).take 3

def rows : List Word := [
  [0,1,2,1,2,0,0,1,2,0,1,2], [0,1,2,1,2,0,0,1,3,0,1,3],
  [0,1,2,1,2,0,0,0,1,0,0,1], [0,1,2,1,2,0,0,3,3,0,3,3],
  [0,1,2,1,2,3,0,1,3,0,0,1], [0,1,2,1,2,3,1,2,3,0,1,2],
  [0,0,1,1,2,3,1,2,3,0,0,1], [0,0,1,1,2,3,2,2,3,0,0,2],
  [0,1,2,1,2,3,1,1,3,0,1,1], [0,1,2,1,2,0,0,0,3,0,0,3],
  [0,1,2,1,2,0,0,0,0,0,0,0], [0,1,2,1,2,0,3,3,3,3,3,3]]
def row (k : Nat) := rows[k]?.getD []

-- An end is identified by its position for originals, and by
-- side and color for cuts (6+c on the left, 10+c on the right).
def tag (w : Word) (i : Nat) :=
  if i < 6 then i else (if i < 9 then 6 else 10) + atPos w i

structure Move where
  x : Nat
  y : Nat
  dest : Nat
  rename : Word
  rev : Bool := false

def depth : List Nat := [0,0,1,1,1,1,2,3,4,5,2,2]

def valid (k a b : Nat) (m : Move) : Bool :=
  let w := row k
  let ps := List.range 12
  let x := (ps.find? (fun i => tag w i == m.x)).getD 12
  let y := (ps.find? (fun i => tag w i == m.y)).getD 12
  let swapped := ps.map fun i =>
    let c := atPos w i
    if i == x || i == y then (if c == a then b else a) else c
  let v := if m.rev then flip swapped else swapped
  x < 12 && y < 12 && x != y && m.dest < k && atPos depth m.dest < atPos depth k && sort m.rename == colors &&
    key (v.map (atPos m.rename)) == key (row m.dest)

-- Each compatible pairing is a bijection of the two lists.
def hit : Word → Word → List Move → Bool
  | [], ys, _ => ys.isEmpty
  | x::xs, ys, ms => ys.all fun y =>
      ms.any (fun m => (m.x == x && m.y == y) || (m.x == y && m.y == x)) ||
        hit xs (ys.erase y) ms

def step (k a b : Nat) (ms : List Move) : Bool :=
  let w := row k
  let ends := (List.range 12).filter fun i => atPos w i == a || atPos w i == b
  let (xs,ys) := ends.partition fun i => (atPos w i == a) == (i < 3 || (6 ≤ i && i < 9))
  xs.length == ys.length && ms.all (valid k a b) &&
    hit (xs.map (tag w)) (ys.map (tag w)) ms

def certificate : Bool :=
  (depth.take 2 == [0,0]) && depth.length == 12 && depth.all (fun n => n ≤ 5) &&
  step 2 0 3 [⟨6,10,1,colors,false⟩] &&
  step 3 1 3 [⟨9,13,1,colors,false⟩] &&
  step 4 0 3 [⟨0,10,1,[3,1,2,0],false⟩,⟨5,10,1,colors,false⟩] &&
  step 5 0 3 [⟨0,9,1,[3,0,1,2],false⟩,⟨0,10,0,[3,0,1,2],false⟩] &&
  step 6 0 3 [⟨1,9,4,[0,1,3,2],false⟩,⟨1,10,5,[0,1,3,2],false⟩] &&
  step 7 1 2 [⟨2,8,6,[0,2,1,3],false⟩,⟨8,12,6,colors,false⟩] &&
  step 8 0 1 [⟨1,11,7,[0,2,1,3],false⟩,⟨7,11,4,colors,false⟩] &&
  step 9 1 3 [⟨1,3,2,[0,3,2,1],false⟩,⟨1,9,8,[1,0,2,3],true⟩] &&
  step 10 0 1 [⟨6,10,2,colors,false⟩] &&
  step 11 0 3 [⟨9,13,3,colors,false⟩]

theorem single_paths : certificate = true := by decide +kernel

def targets : Bool :=
  let reps := [0,1,2,3,9,10,11].map (fun i => key (row i))
  let perms : List Word := [colors,[0,2,1,3],[1,0,2,3],[1,2,0,3],[2,0,1,3],[2,1,0,3]]
  perms.all (fun p => sort p == colors) &&
  [[0,1,2,1,2,0],[0,1,2,2,0,1]].all fun z =>
    colors.all fun a => colors.all fun b => colors.all fun c =>
      if a ≤ b && b ≤ c then
        perms.any fun p =>
          let v := (z ++ [a,b,c,a,b,c]).map (atPos p)
          reps.contains (key v) || reps.contains (key (flip v))
      else true

theorem cover_targets : targets = true := by decide +kernel

end TwoStars.SinglePath
#print axioms TwoStars.SinglePath.single_paths
#print axioms TwoStars.SinglePath.cover_targets
