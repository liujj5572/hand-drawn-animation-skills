"""Check deterministic motion invariants using the runnable example."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from organic_crawl import validate

if __name__ == '__main__':
    result = validate()
    assert result['frame_count'] == 96
    assert result['maximum_planted_control_drift_px'] < 1e-8
    print('Motion regression passed:', result)
