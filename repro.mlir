module {
  hw.module @top(in %a : i8, in %b : i8, out out : i8) {
    %0 = comb.add %a, %b : i8
    %1 = comb.add %a, %b : i8  // Redundant operation for CSE
    %2 = comb.mul %0, %1 : i8
    hw.output %2 : i8
  }
}
