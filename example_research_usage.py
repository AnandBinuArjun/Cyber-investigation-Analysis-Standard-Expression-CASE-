"""
Example script demonstrating how a researcher can use the forensic tool 
for developing novel detection techniques with CASE and AFF4 compliance.
"""

import os
import sys
import json

# Add the current directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import ForensicTool


def demonstrate_novel_technique():
    """
    Demonstrate how a researcher can integrate a novel malware detection technique
    with CASE and AFF4 standards for forensic defensibility.
    """
    print("=== Novel Malware Detection Technique Integration ===")
    
    # Create forensic tool instance for our research
    forensic_tool = ForensicTool(
        "Novel Behavioral Malware Detection Research",
        "Research investigation using behavioral analysis for zero-day malware detection"
    )
    
    # Set up AFF4 container for storing evidence and results
    forensic_tool.setup_aff4_container("./novel_detection_research.aff4")
    
    # For demonstration, create sample evidence files
    # In a real scenario, these would be actual forensic artifacts
    
    # Sample memory dump
    memory_dump = "./sample_memory_dump.raw"
    with open(memory_dump, "w") as f:
        f.write("Sample memory dump from infected system")
    
    # Sample disk image
    disk_image = "./sample_disk_image.dd"
    with open(disk_image, "w") as f:
        f.write("Sample disk image with potential malware")
    
    try:
        # Add memory dump evidence
        print("Adding memory dump evidence...")
        memory_evidence_id = forensic_tool.add_evidence(
            memory_dump,
            "MemoryDump",
            "Volatile memory dump from system suspected of zero-day infection"
        )
        print(f"Added memory evidence with ID: {memory_evidence_id}")
        
        # Add disk image evidence
        print("Adding disk image evidence...")
        disk_evidence_id = forensic_tool.add_evidence(
            disk_image,
            "DiskImage",
            "Full disk image from the same infected system"
        )
        print(f"Added disk evidence with ID: {disk_evidence_id}")
        
        # Simulate running our novel detection algorithm on memory dump
        print("Running novel behavioral detection algorithm on memory dump...")
        # This is where a researcher's novel technique would be implemented
        # For demonstration, we'll simulate results
        memory_analysis_results = {
            "algorithm": "BehavioralAnomalyDetector-v2",
            "version": "2.1.0",
            "technique": "Process behavior anomaly scoring",
            "detection_method": "Statistical deviation from baseline behavior",
            "findings": [
                {
                    "process_name": "suspicious_service.exe",
                    "pid": 1245,
                    "anomaly_score": 0.95,
                    "indicators": [
                        "Unusual memory allocation pattern",
                        "Suspicious network connections",
                        "Code injection attempt detected"
                    ],
                    "confidence": "High"
                },
                {
                    "process_name": "system_driver.sys",
                    "pid": 4,
                    "anomaly_score": 0.87,
                    "indicators": [
                        "Unexpected privilege escalation",
                        "Kernel-level memory manipulation"
                    ],
                    "confidence": "Medium"
                }
            ],
            "performance_metrics": {
                "processing_time_seconds": 12.5,
                "memory_usage_mb": 256,
                "false_positive_rate": 0.02
            }
        }
        
        # Record the analysis in CASE ontology
        action_id = forensic_tool.perform_analysis(
            memory_evidence_id,
            "BehavioralAnomalyDetector",
            "2.1.0",
            "Applied novel behavioral anomaly detection to identify zero-day malware patterns",
            memory_analysis_results
        )
        print(f"Recorded analysis with action ID: {action_id}")
        
        # Simulate running our novel detection algorithm on disk image
        print("Running novel signature extraction on disk image...")
        disk_analysis_results = {
            "algorithm": "SignatureExtractor-v3",
            "version": "3.0.1",
            "technique": "Entropy-based payload identification",
            "findings": [
                {
                    "file_path": "/windows/system32/malicious.dll",
                    "entropy_score": 7.9,
                    "suspicion_level": "Critical",
                    "extracted_indicators": [
                        "Polymorphic code segments",
                        "Encrypted communication strings"
                    ]
                }
            ],
            "performance_metrics": {
                "processing_time_seconds": 45.2,
                "files_scanned": 125000,
                "suspicious_files_found": 1
            }
        }
        
        # Record the disk analysis in CASE ontology
        disk_action_id = forensic_tool.perform_analysis(
            disk_evidence_id,
            "SignatureExtractor",
            "3.0.1",
            "Applied entropy-based signature extraction to identify polymorphic malware",
            disk_analysis_results
        )
        print(f"Recorded disk analysis with action ID: {disk_action_id}")
        
        # Correlate findings between memory and disk evidence
        correlation_results = {
            "correlation_analysis": "Cross-referenced memory anomalies with disk artifacts",
            "linked_findings": [
                {
                    "memory_process": "suspicious_service.exe",
                    "disk_artifact": "/windows/system32/malicious.dll",
                    "relationship": "Process loaded module from suspicious file",
                    "evidence_strength": "Strong"
                }
            ],
            "conclusion": "Confirmed zero-day malware with behavioral evasion techniques"
        }
        
        # Add correlation analysis
        correlation_action_id = forensic_tool.perform_analysis(
            memory_evidence_id,  # Using memory evidence as primary
            "CrossEvidenceCorrelator",
            "1.0.0",
            "Correlated findings between memory dump and disk image to confirm infection pathway",
            correlation_results
        )
        print(f"Recorded correlation analysis with action ID: {correlation_action_id}")
        
        # Finalize the forensic package
        print("Finalizing forensic package with CASE and AFF4 integration...")
        package_path = forensic_tool.finalize_forensic_package("./novel_detection_research.aff4")
        print(f"Created research forensic package at: {package_path}")
        
        # Display summary of CASE data
        print("\n=== Generated CASE Data Summary ===")
        case_data = json.loads(forensic_tool.case.get_case_json())
        print(f"Investigation: {case_data['@graph'][0]['uco-core:name']}")
        print(f"Evidence items: {len([item for item in case_data['@graph'] if item['@type'] == 'uco-core:Item'])}")
        print(f"Analytical actions: {len([item for item in case_data['@graph'] if item['@type'] == 'case:Action'])}")
        print(f"Results documented: {len([item for item in case_data['@graph'] if 'result' in item['@id']])}")
        
        print("\nResearch integration completed successfully!")
        print("The forensic package is now ready for peer review and contains:")
        print("- All evidence with full traceability")
        print("- Detailed documentation of analytical methods")
        print("- Structured results from novel detection techniques")
        print("- Compliance with CASE ontology for interoperability")
        print("- AFF4 container for standardized evidence storage")
        
    finally:
        # Clean up sample files
        for file_path in [memory_dump, disk_image]:
            if os.path.exists(file_path):
                os.remove(file_path)


if __name__ == "__main__":
    demonstrate_novel_technique()