"""
Test script to verify the integration of CASE and AFF4 components.
"""

import os
import sys
import json

# Add the current directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import ForensicTool
from case_integration.case_ontology import CaseOntology
from aff4_integration.aff4_handler import Aff4Handler


def test_case_ontology():
    """Test the CASE ontology implementation."""
    print("Testing CASE Ontology...")
    
    case = CaseOntology()
    
    # Create investigation
    investigation_id = case.create_investigation(
        "Test Investigation",
        "Test investigation for verification"
    )
    assert investigation_id.startswith("investigation-")
    
    # Add evidence
    evidence_id = case.add_evidence(
        investigation_id,
        "/test/evidence.txt",
        "TestEvidence",
        "Test evidence for verification"
    )
    assert evidence_id.startswith("evidence-")
    
    # Add action
    action_id = case.add_analytical_action(
        evidence_id,
        "TestTool",
        "1.0.0",
        "Test action for verification"
    )
    assert action_id.startswith("action-")
    
    # Add result
    result_id = case.add_result(
        action_id,
        "Test result",
        {"test_key": "test_value"}
    )
    assert result_id.startswith("result-")
    
    # Verify data structure
    case_data = json.loads(case.get_case_json())
    assert "@context" in case_data
    assert "@graph" in case_data
    assert len(case_data["@graph"]) == 7  # investigation, evidence, relationship, action, relationship, result, relationship
    
    print("CASE Ontology test passed!")


def test_aff4_handler():
    """Test the AFF4 handler implementation."""
    print("Testing AFF4 Handler...")
    
    # Create a dummy evidence file for testing
    dummy_evidence = "./test_evidence.txt"
    with open(dummy_evidence, "w") as f:
        f.write("Test evidence content")
    
    try:
        aff4_handler = Aff4Handler("./test_container.aff4")
        
        # Test compression setting
        aff4_handler.set_compression("deflate")
        assert aff4_handler.compression == "deflate"
        
        # Test hash algorithm setting
        aff4_handler.set_hash_algorithm("sha256")
        assert aff4_handler.hash_algorithm == "sha256"
        
        # Add evidence segment
        segment_info = aff4_handler.add_evidence_segment(
            dummy_evidence,
            "test_segment",
            "Test segment for verification"
        )
        assert segment_info["segment_name"] == "test_segment"
        assert segment_info["evidence_path"] == dummy_evidence
        assert "hash_value" in segment_info
        
        # Add metadata segment
        metadata_info = aff4_handler.add_metadata_segment(
            {"test": "metadata"},
            "test_metadata"
        )
        assert metadata_info["segment_name"] == "test_metadata"
        assert metadata_info["type"] == "metadata"
        
        # Create container
        container_path = aff4_handler.create_aff4_container()
        assert container_path.endswith(".meta")  # Our implementation creates a metadata file
        
        # Verify container info
        container_info = aff4_handler.get_container_info()
        assert "segments" in container_info
        assert "metadata_segments" in container_info
        assert len(container_info["segments"]) == 1
        assert len(container_info["metadata_segments"]) == 1
        
        print("AFF4 Handler test passed!")
        
    finally:
        # Clean up test files
        if os.path.exists(dummy_evidence):
            os.remove(dummy_evidence)
        container_meta = "./test_container.aff4.meta"
        if os.path.exists(container_meta):
            os.remove(container_meta)


def test_forensic_tool():
    """Test the main forensic tool integration."""
    print("Testing Forensic Tool Integration...")
    
    forensic_tool = ForensicTool(
        "Test Integration Investigation",
        "Test investigation for integration verification"
    )
    
    # Set up AFF4 container
    forensic_tool.setup_aff4_container("./test_integration.aff4")
    
    # Create dummy evidence
    dummy_evidence = "./integration_test_evidence.txt"
    with open(dummy_evidence, "w") as f:
        f.write("Integration test evidence content")
    
    try:
        # Add evidence
        evidence_id = forensic_tool.add_evidence(
            dummy_evidence,
            "IntegrationTestEvidence",
            "Evidence for integration testing"
        )
        assert evidence_id.startswith("evidence-")
        
        # Perform analysis
        action_id = forensic_tool.perform_analysis(
            evidence_id,
            "IntegrationTestTool",
            "1.0.0",
            "Integration test analysis",
            {"integration_test": "result"}
        )
        assert action_id.startswith("action-")
        
        # Finalize package
        package_path = forensic_tool.finalize_forensic_package("./test_integration.aff4")
        assert package_path.endswith(".meta")  # Our implementation creates a metadata file
        
        # Verify CASE data was generated
        assert os.path.exists("test_integration_case.json")
        
        print("Forensic Tool Integration test passed!")
        
    finally:
        # Clean up test files
        test_files = [
            dummy_evidence,
            "./test_integration.aff4.meta",
            "test_integration_case.json"
        ]
        for file_path in test_files:
            if os.path.exists(file_path):
                os.remove(file_path)


def run_all_tests():
    """Run all integration tests."""
    print("Running all integration tests...\n")
    
    try:
        test_case_ontology()
        print()
        test_aff4_handler()
        print()
        test_forensic_tool()
        print()
        print("All tests passed! Integration is working correctly.")
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        raise


if __name__ == "__main__":
    run_all_tests()