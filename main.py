"""
Main module for the forensic tool integrating CASE and AFF4 standards.
"""

import os
import sys
import json
from typing import Dict, Any

# Add the current directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from case_integration.case_ontology import CaseOntology
from aff4_integration.aff4_handler import Aff4Handler


class ForensicTool:
    """
    Main forensic tool integrating CASE ontology and AFF4 container formats.
    """
    
    def __init__(self, investigation_name: str, description: str):
        """
        Initialize the forensic tool.
        
        Args:
            investigation_name: Name of the investigation
            description: Description of the investigation
        """
        # Initialize CASE ontology
        self.case = CaseOntology()
        self.investigation_id = self.case.create_investigation(
            investigation_name, description
        )
        
        # Initialize AFF4 handler
        self.aff4_handler = None
        
    def setup_aff4_container(self, container_path: str) -> None:
        """
        Set up an AFF4 container for evidence storage.
        
        Args:
            container_path: Path for the AFF4 container
        """
        self.aff4_handler = Aff4Handler(container_path)
    
    def add_evidence(self, evidence_path: str, evidence_type: str, 
                    description: str) -> str:
        """
        Add evidence to both CASE ontology and AFF4 container.
        
        Args:
            evidence_path: Path to the evidence file
            evidence_type: Type of evidence (e.g., "MemoryDump", "DiskImage")
            description: Description of the evidence
            
        Returns:
            Evidence ID
        """
        if not os.path.exists(evidence_path):
            raise FileNotFoundError(f"Evidence file not found: {evidence_path}")
        
        # Add to CASE ontology
        evidence_id = self.case.add_evidence(
            self.investigation_id, evidence_path, evidence_type, description
        )
        
        # Add to AFF4 container if initialized
        if self.aff4_handler:
            segment_name = os.path.basename(evidence_path)
            self.aff4_handler.add_evidence_segment(
                evidence_path, segment_name, description
            )
        
        return evidence_id
    
    def perform_analysis(self, evidence_id: str, tool_name: str, 
                        tool_version: str, action_description: str,
                        result_data: Dict[Any, Any] | None = None) -> str:
        """
        Perform analysis on evidence and record in CASE ontology.
        
        Args:
            evidence_id: ID of the evidence
            tool_name: Name of the analysis tool
            tool_version: Version of the analysis tool
            action_description: Description of the analysis performed
            result_data: Structured data about the analysis results
            
        Returns:
            Action ID
        """
        # Add analytical action to CASE ontology
        action_id = self.case.add_analytical_action(
            evidence_id, tool_name, tool_version, action_description
        )
        
        # Add result if provided
        if result_data:
            self.case.add_result(action_id, "Analysis Results", result_data)
        
        return action_id
    
    def integrate_case_with_aff4(self) -> None:
        """
        Integrate CASE ontology data with AFF4 container.
        """
        if not self.aff4_handler:
            raise RuntimeError("AFF4 handler not initialized")
        
        # Get CASE data and integrate with AFF4
        case_data = json.loads(self.case.get_case_json())
        self.aff4_handler.integrate_with_case(case_data)
    
    def finalize_forensic_package(self, output_path: str | None = None) -> str:
        """
        Finalize the forensic package by creating AFF4 container with all data.
        
        Args:
            output_path: Path for the output AFF4 container
            
        Returns:
            Path to the created forensic package
        """
        if not self.aff4_handler:
            raise RuntimeError("AFF4 handler not initialized")
        
        # Integrate CASE data with AFF4
        self.integrate_case_with_aff4()
        
        # Create AFF4 container
        container_path = self.aff4_handler.create_aff4_container()
        
        # Also export CASE data separately for reference
        case_output_path = output_path.replace(".aff4", "_case.json") if output_path else "case_data.json"
        self.case.export_case(case_output_path)
        
        return container_path


# Example usage
if __name__ == "__main__":
    # Create forensic tool instance
    forensic_tool = ForensicTool(
        "Malware Analysis Investigation",
        "Comprehensive analysis of suspected malware activity"
    )
    
    # Set up AFF4 container
    forensic_tool.setup_aff4_container("./malware_analysis.aff4")
    
    # For demonstration, create a dummy evidence file
    dummy_evidence = "./sample_memory_dump.raw"
    with open(dummy_evidence, "w") as f:
        f.write("Sample memory dump data for forensic analysis")
    
    try:
        # Add evidence
        evidence_id = forensic_tool.add_evidence(
            dummy_evidence,
            "MemoryDump",
            "Memory dump from suspected compromised system"
        )
        print(f"Added evidence with ID: {evidence_id}")
        
        # Perform analysis
        action_id = forensic_tool.perform_analysis(
            evidence_id,
            "CustomMalwareDetector",
            "1.0.0",
            "Scanned memory dump for known malware signatures",
            {
                "detection_count": 3,
                "threats_identified": ["Trojan.Generic.123", "Ransomware.Sample.456"],
                "confidence_score": 0.92
            }
        )
        print(f"Performed analysis with action ID: {action_id}")
        
        # Finalize forensic package
        package_path = forensic_tool.finalize_forensic_package("./malware_analysis.aff4")
        print(f"Created forensic package at: {package_path}")
        
        # Display CASE data
        print("\nGenerated CASE Data:")
        print(forensic_tool.case.get_case_json())
        
    finally:
        # Clean up dummy file
        if os.path.exists(dummy_evidence):
            os.remove(dummy_evidence)