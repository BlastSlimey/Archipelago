from typing import Any

from ...output import Shapez2ScenarioContainer

possible_patch_layouts = (
    ((-1, 0), (1, 0), (-1, 1)),
    ((-1, 0), (1, 0), (0, 1)),
    ((-1, 0), (1, 0), (1, 1)),
    ((-1, 0), (0, 1), (1, 1)),
    ((-1, 0), (0, 1), (-1, 1)),
    ((-1, 0), (0, 1), (0, 2)),
    ((-1, 0), (-1, 1), (-1, 2)),
    ((1, 0), (0, 1), (1, 1)),
    ((1, 0), (0, 1), (-1, 1)),
    ((1, 0), (0, 1), (0, 2)),
    ((1, 0), (1, 1), (1, 2)),
    ((0, 1), (-1, 1), (1, 1)),
    ((0, 1), (-1, 1), (0, 2)),
    ((0, 1), (-1, 1), (-1, 2)),
    ((0, 1), (1, 1), (0, 2)),
    ((0, 1), (1, 1), (1, 2)),
    ((0, 1), (0, 2), (0, 3)),
    ((0, 1), (0, 2), (1, 2)),
    ((0, 1), (0, 2), (-1, 2)),
)


def get_fixed_patches(container: "Shapez2ScenarioContainer") -> list[dict[str, Any]]:
    if container.world.options.shape_configuration == "tetragonal":
        shapes_order = ["RuRuRuRu", "SuSuSuSu", "CuCuCuCu", "WuWuWuWu"]
    else:
        shapes_order = ["FuFuFuFuFuFu", "GuGuGuGuGuGu", "HuHuHuHuHuHu"]
        shapes_order.append(container.world.random.choice(shapes_order))
    container.world.random.shuffle(shapes_order)
    patterns = list(possible_patch_layouts)
    container.world.random.shuffle(patterns)
    return [
        {
            "Shape": shapes_order[0],
            "Position_LC": {"x": 31, "y": 30},
            "LocalTiles": [{}, *({"x": -coords[0], "y": -coords[1]} for coords in patterns[1])]
        },
        {
            "Shape": shapes_order[1],
            "Position_LC": {"x": 31, "y": 34},
            "LocalTiles": [{}, *({"x": coords[0], "y": coords[1]} for coords in patterns[0])]
        },
        {
            "Shape": shapes_order[2],
            "Position_LC": {"x": 29, "y": 32},
            "LocalTiles": [{}, *({"x": -coords[1], "y": coords[0]} for coords in patterns[2])]
        },
        {
            "Shape": shapes_order[3],
            "Position_LC": {"x": 33, "y": 32},
            "LocalTiles": [{}, *({"x": coords[1], "y": -coords[0]} for coords in patterns[3])]
        }
    ]


def get_starting_chunks(container: "Shapez2ScenarioContainer") -> list[dict[str, Any]]:
    return [
        {
            "GuaranteedShapePatches": (["CuCuCuCu", "RuRuRuRu", "SuSuSuSu", "WuWuWuWu"]
                                       if container.world.options.shape_configuration == "tetragonal"
                                       else ["FuFuFuFuFuFu", "GuGuGuGuGuGu", "HuHuHuHuHuHu"]),
            "GuaranteedColorPatches": ["r", "b", "g"]
        }
    ]
