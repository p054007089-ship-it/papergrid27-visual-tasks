window.AETHER_CONFIG = {
  title: "AETHER LOTUS",
  version: "1.0.0",
  arenaRadius: 17.5,
  boss: {
    name: "CHRYSANTHEMUM-IX",
    maxHp: 2200,
    x: 0.0,
    z: -10.8,
    hitRadius: 2.4,
    phases: [
      { id: 1, name: "Dual Spiral Garden", hpMin: 0.66, spiralArms: 8, spiralRate: 0.22, bulletSpeed: 7.6, aimInterval: 1.35 },
      { id: 2, name: "Petal Ring Curtains", hpMin: 0.33, ringCount: 18, ringRate: 1.05, bulletSpeed: 8.1, aimInterval: 0.95 },
      { id: 3, name: "Golden Kintsugi Bloom", hpMin: 0.00, spiralArms: 10, spiralRate: 0.19, bulletSpeed: 8.8, ringCount: 16 }
    ]
  },
  player: {
    spawnX: 0.0,
    spawnZ: 10.5,
    moveSpeed: 12.2,
    focusSpeed: 5.8,
    hitRadius: 0.38,
    grazeRadius: 2.1,
    maxShields: 3,
    startBombs: 3,
    fireRate: 0.085,
    bulletDmg: 8.5,
    focusDmgMult: 1.35
  },
  bomb: {
    maxRadius: 28.0,
    expandSpeed: 30.0,
    bossDamage: 85.0
  }
};
