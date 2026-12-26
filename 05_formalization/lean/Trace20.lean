-- Generated from audit/s6-certificate.json by generate_traces.py
import Switch
namespace TwoStars.Switch
set_option maxHeartbeats 20000000
set_option maxRecDepth 20000

def rounds20 : List (List Step) := [
  [
    ([0,1,2,1,2,0,0,0,0,0],0,3),
    ([0,1,2,1,2,0,1,1,1,1],1,3),
    ([0,1,2,1,2,0,2,2,2,2],2,3),
    ([0,1,2,1,2,0,3,3,3,3],0,3),
    ([0,1,2,2,0,1,0,0,0,0],0,3),
    ([0,1,2,2,0,1,1,1,1,1],1,3),
    ([0,1,2,2,0,1,2,2,2,2],2,3),
    ([0,1,2,2,0,1,3,3,3,3],0,3)]]

theorem replay20 : replay 2 0 (lifts 2 0) rounds20 = true := by
  decide +kernel

theorem progress20 : Progress 2 0 :=
  progress_of_replay _ _ _ replay20
end TwoStars.Switch
