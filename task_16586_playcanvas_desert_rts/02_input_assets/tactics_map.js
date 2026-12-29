window.DUNE_MAP = {
  title: "DUNE RELAY",
  version: "1.0.0",
  fieldW: 46.0,
  fieldD: 34.0,
  flags: [
    { id: "OUTPOST", x: -14.8, z:  2.2, owner: "blue", prog:  1.0 },
    { id: "DEPOT",   x:   1.2, z: -5.6, owner: "red",  prog: -1.0 },
    { id: "RELAY",   x:  14.4, z:  4.6, owner: "red",  prog: -1.0 }
  ],
  cover: [
    { id: "b0", x: -7.8, z: -3.2, w: 3.4, d: 1.15, kind: "container" },
    { id: "b1", x: -6.8, z:  5.8, w: 3.6, d: 1.10, kind: "sandbag" },
    { id: "b2", x:  4.6, z: -1.2, w: 3.2, d: 1.15, kind: "sandbag" },
    { id: "b3", x:  7.8, z: -7.8, w: 3.6, d: 1.25, kind: "container" },
    { id: "b4", x:  8.2, z:  7.4, w: 3.4, d: 1.10, kind: "sandbag" },
    { id: "b5", x: 15.2, z: -1.4, w: 1.25, d: 3.6, kind: "container" }
  ],
  barrels: [
    { id: "f0", x:  0.6, z: -8.2 },
    { id: "f1", x:  3.2, z: -5.2 },
    { id: "f2", x: 12.6, z:  3.4 }
  ],
  blueSquad: [
    { id: "strider", name: "STRIDER-1", role: "Scout", x: -15.6, z: -0.8, hp: 115, speed: 7.6, range: 14.0, dmg: 12, rate: 0.54 },
    { id: "vulcan",  name: "VULCAN-2",  role: "Heavy", x: -12.6, z:  2.4, hp: 165, speed: 5.5, range: 13.0, dmg: 10, rate: 0.58 },
    { id: "nomad",   name: "NOMAD-3",   role: "Tech",  x: -15.2, z:  5.2, hp:  95, speed: 6.2, range: 18.2, dmg: 18, rate: 1.10 }
  ],
  redSquad: [
    { id: "raider0", x:  0.4, z: -7.6, hp: 90, range: 13.0, dmg: 9, rate: 0.78 },
    { id: "raider1", x:  3.4, z: -4.6, hp: 85, range: 13.0, dmg: 9, rate: 0.78 },
    { id: "raider2", x: 12.2, z:  2.8, hp: 85, range: 13.5, dmg: 9, rate: 0.76 },
    { id: "raider3", x: 15.6, z:  6.0, hp: 85, range: 13.5, dmg: 9, rate: 0.76 }
  ]
};
