#!/usr/bin/env python3
"""Routine Builder - build step-by-step routines and run them like a checklist.
Usage: python3 routine_builder.py --demo | create "Morning" "Wake up,Brush teeth,Exercise,Breakfast" | list | run Morning --auto
"""
import argparse, json, os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "routines.json")
def load():
    if os.path.exists(DATA):
        with open(DATA) as f: return json.load(f)
    return {}
def save(routines):
    with open(DATA, "w") as f: json.dump(routines, f, indent=2)
def create_routine(name, steps):
    if isinstance(steps, str): steps = [s.strip() for s in steps.split(",") if s.strip()]
    routines = load(); routines[name] = {"steps": steps, "times_completed": 0}; save(routines)
    print(f"Routine '{name}' created with {len(steps)} step(s)."); return routines
def list_routines():
    routines = load()
    if not routines: print("No routines yet."); return
    print("Your Routines"); print("-" * 45)
    for name, r in routines.items():
        print(f"{name} — {len(r['steps'])} steps, completed {r['times_completed']} time(s)")
        for i, s in enumerate(r["steps"], 1): print(f"  {i}. {s}")
def run_routine(name, auto=False):
    routines = load()
    if name not in routines: print(f"No routine named '{name}'."); return False
    steps = routines[name]["steps"]; print(f"Running routine: {name}"); done = 0
    for i, step in enumerate(steps, 1):
        if auto: print(f"  [{i}/{len(steps)}] {step} — done"); done += 1
        else:
            answer = input(f"  [{i}/{len(steps)}] {step} — done? (y/n, q to quit): ").strip().lower()
            if answer == "q": break
            if answer == "y": done += 1
    routines[name]["times_completed"] += 1; save(routines)
    print(f"Routine finished: {done}/{len(steps)} steps done. Total completions: {routines[name]['times_completed']}"); return True
def demo():
    if os.path.exists(DATA): os.remove(DATA)
    create_routine("Morning", "Wake up at 6:30,Drink water,Brush teeth,Exercise 20 min,Breakfast,Review today's plan")
    create_routine("Night", "Pack school bag,Review tomorrow's plan,Read 10 pages,Sleep by 22:00")
    list_routines(); print(); run_routine("Morning", auto=True)
def interactive():
    while True:
        print("\n--- Routine Builder ---")
        print("1. View routines  2. Create routine  3. Run routine  4. Exit")
        c = input("Choose: ").strip()
        if c == "1": list_routines()
        elif c == "2":
            name = input("Routine name: ").strip(); steps = input("Steps, comma-separated: ").strip()
            if name and steps: create_routine(name, steps)
        elif c == "3": run_routine(input("Routine name: ").strip())
        elif c == "4": break
        else: print("Choose 1-4.")
def main():
    p = argparse.ArgumentParser(description="Routine Builder")
    p.add_argument("--demo", action="store_true")
    p.add_argument("--auto", action="store_true")
    p.add_argument("cmd", nargs="?", choices=["create", "list", "run"])
    p.add_argument("args", nargs="*")
    a = p.parse_args()
    if a.demo: demo()
    elif a.cmd == "create" and len(a.args) >= 2: create_routine(a.args[0], a.args[1])
    elif a.cmd == "list": list_routines()
    elif a.cmd == "run" and a.args: run_routine(a.args[0], auto=a.auto)
    else: interactive()
if __name__ == "__main__": main()
