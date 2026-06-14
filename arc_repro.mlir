module {
  arc.define @or_arc(%arg0: i8, %arg1: i8) -> i8 {
    %0 = comb.or %arg0, %arg1 : i8
    arc.output %0 : i8
  }

  arc.model @top io !hw.modty<input a : i8, input b : i8, output out : i8> {
  ^bb0(%arg0: !arc.storage):
    %0 = arc.root_input "a", %arg0 : (!arc.storage) -> !arc.state<i8>
    %1 = arc.root_input "b", %arg0 : (!arc.storage) -> !arc.state<i8>
    %2 = arc.root_output "out", %arg0 : (!arc.storage) -> !arc.state<i8>

    arc.initial {
      %reg_init = arc.alloc_state %arg0 : (!arc.storage) -> !arc.state<i8>
    }

    %a = arc.state_read %0 : !arc.state<i8>
    %b = arc.state_read %1 : !arc.state<i8>
    
    %res = arc.call @or_arc(%a, %b) : (i8, i8) -> i8
    
    arc.state_write %2 = %res : !arc.state<i8>
  }
}
