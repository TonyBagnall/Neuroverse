"""List, build or verify source-reproducible Neuroverse problems."""

import argparse
import json

from neuroverse.loading import available_problems, load_problem, verify_archive


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    build = commands.add_parser("build")
    build.add_argument("problem", choices=available_problems())
    build.add_argument("--cache-dir", required=True)
    build.add_argument("--output-dir", required=True)
    build.add_argument("--offline", action="store_true")
    verify = commands.add_parser("verify")
    verify.add_argument("problem", choices=available_problems())
    verify.add_argument("problem_dir")
    args = parser.parse_args()
    if args.command == "list":
        print("\n".join(available_problems()))
        return 0
    if args.command == "build":
        problem = load_problem(args.problem, cache_dir=args.cache_dir, download=not args.offline)
        problem_dir = problem.save(args.output_dir)
        print(problem_dir)
    else:
        problem_dir = args.problem_dir
    differences = verify_archive(args.problem, problem_dir)
    if differences:
        print(json.dumps(differences, indent=2))
        return 1
    print("All four files match the archived SHA-256 hashes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
