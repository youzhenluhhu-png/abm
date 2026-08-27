"""Simple agent-based model with movement and infection spread."""
from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from typing import Iterable


@dataclass
class Agent:
    """An agent with a position and health state."""

    x: int
    y: int
    state: str = "S"  # S: susceptible, I: infected, R: recovered

    def move(self, grid_size: int, rng: random.Random) -> None:
        dx, dy = rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1), (0, 0)])
        self.x = (self.x + dx) % grid_size
        self.y = (self.y + dy) % grid_size


class SimpleABM:
    """A minimal agent-based model with movement and infection dynamics."""

    def __init__(
        self,
        *,
        population: int = 50,
        grid_size: int = 10,
        initial_infected: int = 3,
        infection_prob: float = 0.2,
        recovery_steps: int = 5,
        seed: int | None = None,
    ) -> None:
        if initial_infected > population:
            raise ValueError("initial_infected cannot exceed population")
        self.grid_size = grid_size
        self.infection_prob = infection_prob
        self.recovery_steps = recovery_steps
        self.rng = random.Random(seed)
        self.infection_clock: dict[int, int] = {}
        self.agents = self._spawn_agents(population, initial_infected)

    def _spawn_agents(self, population: int, initial_infected: int) -> list[Agent]:
        agents = [
            Agent(
                x=self.rng.randrange(self.grid_size),
                y=self.rng.randrange(self.grid_size),
                state="S",
            )
            for _ in range(population)
        ]
        infected_indices = self.rng.sample(range(population), initial_infected)
        for idx in infected_indices:
            agents[idx].state = "I"
            self.infection_clock[idx] = 0
        return agents

    def step(self) -> None:
        for agent in self.agents:
            agent.move(self.grid_size, self.rng)
        self._spread_infection()
        self._recover_agents()

    def _spread_infection(self) -> None:
        positions = self._agents_by_position()
        for occupants in positions.values():
            if not any(agent.state == "I" for agent in occupants):
                continue
            for agent in occupants:
                if agent.state != "S":
                    continue
                if self.rng.random() < self.infection_prob:
                    agent.state = "I"
                    self.infection_clock[self.agents.index(agent)] = 0

    def _recover_agents(self) -> None:
        for idx, agent in enumerate(self.agents):
            if agent.state != "I":
                continue
            self.infection_clock[idx] += 1
            if self.infection_clock[idx] >= self.recovery_steps:
                agent.state = "R"

    def _agents_by_position(self) -> dict[tuple[int, int], list[Agent]]:
        positions: dict[tuple[int, int], list[Agent]] = {}
        for agent in self.agents:
            positions.setdefault((agent.x, agent.y), []).append(agent)
        return positions

    def counts(self) -> dict[str, int]:
        counts = {"S": 0, "I": 0, "R": 0}
        for agent in self.agents:
            counts[agent.state] += 1
        return counts

    def run(self, steps: int) -> Iterable[dict[str, int]]:
        for _ in range(steps):
            self.step()
            yield self.counts()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a simple ABM simulation.")
    parser.add_argument("--population", type=int, default=50)
    parser.add_argument("--grid-size", type=int, default=10)
    parser.add_argument("--initial-infected", type=int, default=3)
    parser.add_argument("--infection-prob", type=float, default=0.2)
    parser.add_argument("--recovery-steps", type=int, default=5)
    parser.add_argument("--steps", type=int, default=20)
    parser.add_argument("--seed", type=int, default=None)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    model = SimpleABM(
        population=args.population,
        grid_size=args.grid_size,
        initial_infected=args.initial_infected,
        infection_prob=args.infection_prob,
        recovery_steps=args.recovery_steps,
        seed=args.seed,
    )
    print("step,S,I,R")
    for step, counts in enumerate(model.run(args.steps), start=1):
        print(f"{step},{counts['S']},{counts['I']},{counts['R']}")


if __name__ == "__main__":
    main()
