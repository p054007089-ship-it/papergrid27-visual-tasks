window.NOIR_LEVEL = {
  "title": "NOIR VAULT",
  "version": "1.0.0",
  "arena": {
    "width": 24,
    "depth": 18,
    "wallHeight": 2.8
  },
  "playerSpawn": {
    "x": -9.2,
    "z": 6.4,
    "coins": 3
  },
  "extraction": {
    "x": -9.2,
    "z": 6.4,
    "radius": 1.65
  },
  "terminal": {
    "x": 8.6,
    "z": 5.4,
    "interactRadius": 2.0
  },
  "laserGate": {
    "x": 0.0,
    "z": -1.5,
    "width": 5.2,
    "depth": 0.35
  },
  "relic": {
    "x": 0.0,
    "z": -6.0,
    "interactRadius": 1.9
  },
  "walls": [
    {
      "id": "outer_n",
      "x": 0,
      "z": -9.25,
      "w": 25.0,
      "d": 0.5,
      "h": 3.0
    },
    {
      "id": "outer_s",
      "x": 0,
      "z": 9.25,
      "w": 25.0,
      "d": 0.5,
      "h": 1.2
    },
    {
      "id": "outer_w",
      "x": -12.25,
      "z": 0,
      "w": 0.5,
      "d": 19.0,
      "h": 2.6
    },
    {
      "id": "outer_e",
      "x": 12.25,
      "z": 0,
      "w": 0.5,
      "d": 19.0,
      "h": 2.6
    },
    {
      "id": "vault_w",
      "x": -6.6,
      "z": -1.5,
      "w": 8.0,
      "d": 0.65,
      "h": 2.4
    },
    {
      "id": "vault_e",
      "x": 6.6,
      "z": -1.5,
      "w": 8.0,
      "d": 0.65,
      "h": 2.4
    },
    {
      "id": "pillar_sw",
      "x": -5.4,
      "z": 4.2,
      "w": 2.2,
      "d": 2.2,
      "h": 2.7
    },
    {
      "id": "pillar_c",
      "x": 0.0,
      "z": 2.8,
      "w": 3.2,
      "d": 1.6,
      "h": 2.5
    },
    {
      "id": "pillar_se",
      "x": 5.2,
      "z": 3.6,
      "w": 2.0,
      "d": 2.2,
      "h": 2.7
    },
    {
      "id": "display_nw",
      "x": -6.2,
      "z": -5.6,
      "w": 1.8,
      "d": 2.2,
      "h": 2.2
    },
    {
      "id": "display_ne",
      "x": 6.2,
      "z": -5.6,
      "w": 1.8,
      "d": 2.2,
      "h": 2.2
    }
  ],
  "guards": [
    {
      "id": "guard_atrium_w",
      "speed": 2.35,
      "chaseSpeed": 4.0,
      "viewRange": 6.4,
      "viewHalfAngleDeg": 31,
      "waypoints": [
        {
          "x": -8.2,
          "z": 1.4
        },
        {
          "x": -2.8,
          "z": 1.2
        },
        {
          "x": -2.8,
          "z": 6.2
        },
        {
          "x": -8.2,
          "z": 5.8
        }
      ]
    },
    {
      "id": "guard_atrium_e",
      "speed": 2.55,
      "chaseSpeed": 4.1,
      "viewRange": 6.6,
      "viewHalfAngleDeg": 30,
      "waypoints": [
        {
          "x": 3.0,
          "z": 6.2
        },
        {
          "x": 9.4,
          "z": 6.0
        },
        {
          "x": 9.4,
          "z": 1.2
        },
        {
          "x": 3.0,
          "z": 1.2
        }
      ]
    },
    {
      "id": "guard_vault",
      "speed": 2.7,
      "chaseSpeed": 4.25,
      "viewRange": 6.8,
      "viewHalfAngleDeg": 34,
      "waypoints": [
        {
          "x": -4.0,
          "z": -4.6
        },
        {
          "x": 4.0,
          "z": -4.6
        },
        {
          "x": 4.0,
          "z": -7.4
        },
        {
          "x": -4.0,
          "z": -7.4
        }
      ]
    }
  ]
};
