import sys
import os
import json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.layer3.reporting import generate_stix_report

def test_layer3():
    print("Testing Layer 3...")
    
    # Test STIX Generation
    report_json = generate_stix_report("Test content", 85.5, 70.0, 40.0)
    report = json.loads(report_json)
    
    assert report['type'] == 'bundle', "Root type should be bundle"
    assert len(report['objects']) == 2, "Should have report and indicator objects"
    
    print("STIX Report Generated Successfully")
    print(json.dumps(report, indent=2))
    
    print("Layer 3 Tests Completed Successfully")

if __name__ == "__main__":
    test_layer3()
