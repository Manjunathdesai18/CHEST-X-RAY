# Architecture Diagrams

This directory contains standalone Mermaid diagram files for the Chest X-Ray Diagnostics System.

## Files

### Architecture Diagrams

1. **system_architecture.mmd** - Three-tier system architecture diagram showing Client Layer, Presentation Layer, Application Layer, Data Layer, and External Dependencies.

2. **system_perspective.mmd** - System perspective diagram showing external user view and internal system boundary with User Interface Layer, Processing Pipeline, and Data Management.

3. **context_diagram.mmd** - Context diagram illustrating the system as a central processing unit interacting with external entities (Users, Browsers, File System, Model Repository) and supporting systems (PyTorch, OpenCV, Flask, SQLite, TorchXRayVision, FPDF).

### UML Diagrams

4. **activity_diagram.mmd** - Activity diagram showing the complete workflow from user authentication through image analysis to report generation, including all decision points and process flows.

5. **use_case_diagram.mmd** - Use case diagram identifying all actors (Radiologist, General Practitioner, Medical Student, Healthcare Administrator) and their interactions with system use cases.

6. **class_diagram.mmd** - Class diagram showing the system's object-oriented structure, including classes, attributes, methods, and relationships between components.

7. **sequence_diagram.mmd** - Sequence diagram detailing the interaction sequence for the image analysis workflow, showing message exchanges between all system components.

### Documentation Files

- **ARCHITECTURE_DIAGRAMS.md** - Comprehensive document containing all three architecture diagrams
- **UML_DIAGRAMS.md** - Comprehensive document containing all four UML diagrams

## Viewing the Diagrams

### Online Viewers
- [Mermaid Live Editor](https://mermaid.live/) - Copy and paste the `.mmd` file contents
- [GitHub](https://github.com) - View directly in repositories that support Mermaid
- [GitLab](https://gitlab.com) - Native Mermaid support

### VS Code Extension
Install the "Markdown Preview Mermaid Support" extension to view diagrams directly in VS Code.

### Command Line
```bash
# Install mermaid-cli
npm install -g @mermaid-js/mermaid-cli

# Generate PNG
mmdc -i system_architecture.mmd -o system_architecture.png

# Generate SVG
mmdc -i system_architecture.mmd -o system_architecture.svg
```

## Diagram Descriptions

### System Architecture Diagram
Shows the complete three-tier architecture:
- **Tier 1 (Presentation)**: Flask templates, static assets, form components
- **Tier 2 (Application)**: Web application layer, business logic, AI processing, reporting
- **Tier 3 (Data)**: SQLite database, file systems for uploads/results/models
- **External Dependencies**: PyTorch, OpenCV, TorchXRayVision, Flask libraries

### System Perspective Diagram
Illustrates the system from user and internal perspectives:
- **External Perspective**: Users and web browsers
- **System Boundary**: 
  - User Interface Layer (all pages)
  - Processing Pipeline (CLAHE, Classification, Segmentation, Heatmap)
  - Data Management (Database and file storage)

### Context Diagram
High-level view of system interactions:
- **External Entities**: Users, Browsers, File System, Model Repository
- **Core System**: Central processing unit with all components
- **Supporting Systems**: All libraries and frameworks used

### Activity Diagram
Complete workflow visualization:
- **Authentication Flow**: Registration, login, session management
- **Image Analysis Flow**: Upload, validation, preprocessing, classification, segmentation
- **Report Generation Flow**: PDF creation and download
- **Decision Points**: Authentication checks, file validation, user actions

### Use Case Diagram
Actor and use case identification:
- **Actors**: Radiologist, General Practitioner, Medical Student, Healthcare Administrator
- **Use Case Categories**: Authentication, Viewing, Image Analysis, Reporting
- **Relationships**: Includes and extends relationships between use cases

### Class Diagram
Object-oriented structure:
- **Core Classes**: User, Flask, XRayAnalyzer, PDFReport
- **Model Classes**: ResNetModel, PSPNetModel
- **Utility Classes**: PreprocessingUtils, FileSystem, Database
- **Relationships**: Composition, association, and dependency relationships

### Sequence Diagram
Detailed interaction sequence:
- **Participants**: User, Browser, Flask, Auth, Database, File System, AI Models
- **Phases**: Authentication, File Upload, Preprocessing, Classification, Segmentation, Results Display, PDF Generation

## Usage

These diagrams can be:
- Embedded in documentation (Markdown files)
- Included in presentations
- Used for system documentation
- Shared with stakeholders
- Referenced in project reports

## Notes

- All diagrams use Mermaid syntax
- Diagrams are color-coded for better visualization
- File paths and component names match the actual codebase
- Diagrams are kept synchronized with the codebase structure


