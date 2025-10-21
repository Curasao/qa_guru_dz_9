from pathlib import Path


def path(file_name: str) -> str:

    base_dir = Path(__file__).parent  # demo_qa_tests/
    file_path = base_dir / 'demo_qa_tests'/'tests' / 'resources' / file_name
    return str(file_path.resolve())