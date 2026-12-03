from typing import TYPE_CHECKING

from . import Processor
from .. import reseed

if TYPE_CHECKING:
    from ... import Shapez2World


@reseed
def get_processors_list(world: "Shapez2World") -> list[list[Processor]]:

    task_processors: list[list[Processor]] = []
    line_count = world.options.jobs_adjustments["Job lines"]

    for i in range(line_count):
        task_count = world.task_counts[i]
        if i < 3 and task_count == 5:  # Ensures that the first three lines **can** always have a sphere 1 shape
            task_count = 4
        task: list[Processor] = []
        for __ in range(task_count):
            Processor.add_random_next(world.random, task, None)
        task_processors.append(task)

    return task_processors


@reseed
def get_shapes_list(
    world: "Shapez2World",
    task_processors: list[list[Processor]]
) -> list[list[str]]:
    from .generator import generate_shape
    from .downgrader import downgrade_shape, distinct_downgrades

    task_shapes: list[list[str]] = []
    growth_gradient = world.options.complexity_growth_gradient["Job lines"]

    for i in range(len(task_processors)):
        task = task_processors[i]
        complexity = len(task) + 1 + growth_gradient * i
        builder = generate_shape(world, task, complexity)
        shapes, builder = distinct_downgrades(world, builder, task.copy(), len(task)-1, complexity, builder.build(), [])
        if i < 3 or (len(task) < 5 and world.random.choice((True, False, False))):
            # Assumes the first three lines always have less than 5 processors
            shapes.insert(0, downgrade_shape(world, builder, [], task[0], complexity).build())
        task_shapes.append(shapes)

    return task_shapes
