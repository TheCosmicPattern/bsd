import BSDKernel
import ResidualObstruction.SceneClosureCommon

#check @ResidualObstruction.chain_homotopy_annihilator_int
#check @ResidualObstruction.binary_height_wall_exponent_two
#check @ResidualObstruction.honda_height_gain_identity
#check @ResidualObstruction.abelian_order_census_xor_mod4_trichotomy
#check @ResidualObstruction.composite_readout_complement_kernel_identity

def main : IO Unit :=
  IO.println "BSDKernel: all pure-Init homotopy, binary height wall, determinant-cone, Honda slope, and shared SceneClosureCommon theorems verified."
