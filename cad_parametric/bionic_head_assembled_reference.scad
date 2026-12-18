// Embodied_Perception_Head — Assembled Spatial Reference Model (Issue #1 Assembly Aid)
$fn = 48;

module bionic_head_reference() {
    // Neck pedestal & basetray
    cylinder(h = 12, d = 110);
    translate([0, 0, 12]) cylinder(h = 46, d = 48);
    // Cranium upper skull dome & cheekbones
    translate([0, 0, 128]) difference() {
        scale([0.86, 1.0, 1.12]) sphere(d = 152);
        // Eye sockets
        for (sx = [-1, 1]) translate([sx * 29, -58, 12]) rotate([90, 0, 0]) cylinder(h = 40, d = 36, center = true);
        // Mouth cavity
        translate([0, -60, -34]) cube([64, 40, 28], center = true);
    }
    // Dual eyeballs + eyelids
    for (sx = [-1, 1]) {
        translate([sx * 29, -54, 140]) sphere(d = 28);
        translate([sx * 29, -68, 149]) rotate([18, 0, 0]) difference() {
            sphere(d = 31);
            translate([0, 0, -16]) cube([36, 36, 32], center = true);
        }
        // Eyebrow bar
        translate([sx * 29, -66, 168]) rotate([0, sx * -6, 0]) cube([30, 8, 5], center = true);
    }
    // Articulated lower jaw (CH0/CH1 MG996R dual hinge axis at z=96, y=-12)
    translate([0, -34, 78]) difference() {
        hull() {
            translate([0, 20, 16]) cube([88, 22, 24], center = true);
            translate([0, -24, -8]) cylinder(h = 20, d = 56, center = true);
        }
        translate([0, -6, 12]) cube([52, 42, 22], center = true);
    }
}

bionic_head_reference();
