window.CINDER_WORLD = {
  title: "CINDER & TIDE",
  version: "1.0.0",
  worldRadius: 64.0,
  waterLevel: 0.0,
  spawn: { x: 0.0, z: 2.0 },
  landmarks: [
    { id: "hub", name: "Wayfarer's Camp", dir: "CENTER", x: 0.0, z: 0.0, radius: 10.0, lore: "A stone cairn marks the convergence of the four old coastal roads." },
    { id: "north_lighthouse", name: "Sun-Dial Lighthouse", dir: "N", x: 0.0, z: -38.0, radius: 14.0, relicOffset: { x: 0.0, z: 6.8 }, lore: "Built from whitewashed limestone; its brass lens still sweeps the Aegean dusk." },
    { id: "east_pier", name: "Sunken Archway Pier", dir: "E", x: 38.0, z: 2.0, radius: 14.0, relicOffset: { x: 1.5, z: 0.0 }, lore: "A timber jetty reaching past the mossy triumphal arch toward calm turquoise shallows." },
    { id: "south_mesa", name: "Basalt Standing Stones", dir: "S", x: 2.0, z: 36.0, radius: 14.0, relicOffset: { x: 0.0, z: -5.5 }, lore: "Dark volcanic monoliths ring an inlaid sundial worn smooth by salt winds." },
    { id: "west_ruins", name: "Terraced Olive Ruins", dir: "W", x: -36.0, z: -2.0, radius: 14.0, relicOffset: { x: 4.2, z: 0.0 }, lore: "Broken sandstone columns sheltered beneath ancient coastal cypress and olive boughs." }
  ],
  shards: [
    { id: "s0", x:   0.0, z: -16.0, biome: "north_path" },
    { id: "s1", x:   6.5, z: -31.0, biome: "north_lighthouse" },
    { id: "s2", x:  18.0, z:   1.5, biome: "east_path" },
    { id: "s3", x:  30.0, z:  -6.5, biome: "east_pier" },
    { id: "s4", x:   1.5, z:  17.5, biome: "south_path" },
    { id: "s5", x:  -6.0, z:  31.0, biome: "south_mesa" },
    { id: "s6", x: -18.0, z:  -0.5, biome: "west_path" },
    { id: "s7", x: -29.0, z:   6.5, biome: "west_ruins" }
  ],
  timesOfDay: ["morning", "golden", "dusk"]
};
