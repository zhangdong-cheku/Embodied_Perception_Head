// ============================================================================
// Embodied_Perception_Head — ESP32-S3 + Dual PCA9685 Electronics Mounting Tray
// Organizes wiring cleanly inside or behind the bionic head pedestal
// ============================================================================

$fn = 48;

tray_w = 118.0;
tray_l = 86.0;
base_t = 3.2;
standoff_h = 6.0;
standoff_od = 6.0;
m3_hole = 2.9;

module standoff(x, y) {
    translate([x, y, base_t])
        difference() {
            cylinder(h = standoff_h, d = standoff_od);
            translate([0, 0, -0.5]) cylinder(h = standoff_h + 1, d = m3_hole);
        }
}

difference() {
    cube([tray_w, tray_l, base_t]);
    // Ventilation & cable-tie slots
    for (x = [18 : 16 : tray_w - 22]) {
        translate([x, 12, -0.5]) cube([8, tray_l - 24, base_t + 1]);
    }
    // 4 corner M4 mounting holes to pedestal
    for (px = [6, tray_w - 6], py = [6, tray_l - 6]) {
        translate([px, py, -0.5]) cylinder(h = base_t + 1, d = 4.3);
    }
}

// PCA9685 standard hole spacing (56 x 19 mm) — left & right bays
for (bx = [12, 12], by = [14, 52]) {
    standoff(bx, by);
    standoff(bx + 56, by);
    standoff(bx, by + 19);
    standoff(bx + 56, by + 19);
}

// ESP32-S3 DevKit standoffs (right side)
for (ex = [82, 108], ey = [16, 68]) {
    standoff(ex, ey);
}
