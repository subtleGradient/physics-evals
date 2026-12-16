# newton-sound

Newton's theory of the speed of sound (Principia, Book II, Propositions 48 to 50), kept as a famous
wrong answer.

## What is claimed

- A slab of fluid is accelerated by the difference of the pressures on its faces (the second law).
- The pressure of the fluid is proportional to its density (Boyle's law).

It follows that pulses travel at w = √(p/ρ). Boyle's law holds at constant temperature, so the
compressions are implicitly isothermal. There are no constants and no parameters, and nothing is
borrowed.

## What it answers

Only `fluid.sound_speed`, from the pressure and the density; it ignores the heat capacities and the
expansion coefficient it is given. Every other observable is out of scope.

## What fails

On matter/water-sound-speed (an eval that is shown but not counted) it FAILS with a closeness of 20 %:

- in steam it is low by the square root of c_p/c_v, 13 % at 380 K, which is the error Newton had in
  air (979 feet per second against a measured 1142) and which Laplace removed in 1816;
- in liquid water it gives 10 m/s against 1500 m/s, because a liquid's pressure is not proportional
  to its density. The theory cannot tell a liquid from a gas and answers anyway.
