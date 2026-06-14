arc.model @top io !hw.modty<input a : i8, input b : i8, output out : i8> {
^bb0(%arg0: !arc.storage):
  arc.initial {
    %0 = arc.alloc_state %arg0 : (!arc.storage) -> !arc.state<i8>
    %1 = arc.alloc_state %arg0 : (!arc.storage) -> !arc.state<i8>
    %2 = arc.alloc_state %arg0 : (!arc.storage) -> !arc.state<i8>
  }
}
