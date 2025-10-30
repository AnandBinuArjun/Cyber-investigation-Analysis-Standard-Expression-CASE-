# Forensic Tool with CASE and AFF4 Integration

This forensic tool implements the Cyber-investigation Analysis Standard Expression (CASE) ontology and Advanced Forensic File Format (AFF4) for digital evidence management and analysis.

## Features

1. **CASE Ontology Integration**: Implements the Cyber-investigation Analysis Standard Expression for structuring and representing digital evidence information with full traceability.
2. **AFF4 Container Support**: Handles forensic imaging with support for storage virtualization, custom metadata, extensible compression, and high-throughput I/O.
3. **Evidence Management**: Add evidence to investigations with full metadata tracking.
4. **Analysis Tracking**: Record analytical actions performed on evidence with tool information and timestamps.
5. **Result Documentation**: Document analysis results with structured data.
6. **Package Generation**: Create forensic packages that combine evidence, analysis, and metadata in standardized formats.

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

Note: For full AFF4 support, you would need to install the pyaff4 library and c-aff4 C++ library separately.

## Usage

### Basic Usage

```python
from forensic_tool.main import ForensicTool

# Create forensic tool instance
forensic_tool = ForensicTool(
    "Investigation Name",
    "Description of the investigation"
)

# Set up AFF4 container
forensic_tool.setup_aff4_container("./investigation.aff4")

# Add evidence
evidence_id = forensic_tool.add_evidence(
    "/path/to/evidence/file",
    "MemoryDump",  # Evidence type
    "Description of the evidence"
)

# Perform analysis
action_id = forensic_tool.perform_analysis(
    evidence_id,
    "AnalysisToolName",
    "1.0.0",  # Tool version
    "Description of the analysis performed",
    {
        "result_key": "result_value",
        "confidence": 0.95
    }  # Optional structured result data
)

# Finalize forensic package
package_path = forensic_tool.finalize_forensic_package("./investigation.aff4")
```

### CASE Ontology Direct Usage

```python
from forensic_tool.case_integration.case_ontology import CaseOntology

# Create CASE ontology instance
case = CaseOntology()

# Create investigation
investigation_id = case.create_investigation(
    "Investigation Name",
    "Investigation Description"
)

# Add evidence
evidence_id = case.add_evidence(
    investigation_id,
    "/path/to/evidence",
    "EvidenceType",
    "Evidence Description"
)

# Add analytical action
action_id = case.add_analytical_action(
    evidence_id,
    "ToolName",
    "ToolVersion",
    "Action Description"
)

# Export CASE data
case.export_case("case_data.json")
```

### AFF4 Handler Direct Usage

```python
from forensic_tool.aff4_integration.aff4_handler import Aff4Handler

# Create AFF4 handler
aff4_handler = Aff4Handler("./forensic_image.aff4")

# Configure compression and hashing
aff4_handler.set_compression("deflate")
aff4_handler.set_hash_algorithm("sha256")

# Add evidence segment
aff4_handler.add_evidence_segment(
    "/path/to/evidence",
    "segment_name",
    "Segment Description"
)

# Create AFF4 container
container_path = aff4_handler.create_aff4_container()
```

## Architecture

The tool is organized into the following modules:

- `main.py`: Main forensic tool integrating CASE and AFF4
- `case_integration/`: Implementation of CASE ontology for digital evidence
- `aff4_integration/`: Implementation of AFF4 container handling
- `case_integration/case_ontology.py`: Core CASE implementation
- `aff4_integration/aff4_handler.py`: Core AFF4 implementation

## Benefits

1. **Traceability**: Full traceability of analysis results back to data sources
2. **Standard Compliance**: Complies with established forensic standards
3. **Interoperability**: Produces standardized outputs compatible with other forensic tools
4. **Scientific Rigor**: Maintains scientific provenance suitable for peer review
5. **Scalability**: Handles high-volume data through AFF4's scalable architecture

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

This project is licensed under the MIT License - see the LICENSE file for details.