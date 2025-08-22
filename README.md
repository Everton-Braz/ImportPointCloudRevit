# Point Cloud Importer for Revit

A pyRevit plugin that enables direct import of point cloud files (.e57, .las, .laz, .xyz, .pts) into Autodesk Revit without requiring ReCap preprocessing.

## Features

### Core Import Functionality
- **Multiple Format Support**: Import .e57, .las/.laz, .xyz, and .pts files directly
- **Single-Click Workflow**: Streamlined import process through Revit ribbon interface
- **Progress Tracking**: Real-time progress indication with cancellation support
- **Background Processing**: Non-blocking import operations using Revit's ExternalEventHandler

### Data Processing & Optimization
- **Density Reduction**: User-configurable point density reduction for performance
- **Coordinate Transformation**: Automatic conversion to Revit coordinate system
- **Positioning Options**: Import at origin, center, or align to base point
- **Bounding Box Filtering**: Optional spatial filtering during import

### Workflow Enhancements
- **Workset Management**: Automatic creation of dedicated "Point Clouds" workset
- **Visibility Control**: Default visibility settings (hidden in all views except 3D)
- **Display Settings**: Point size, color schemes, and transparency controls
- **Point Cloud Management**: View, modify, and delete imported point clouds

## Installation

### Prerequisites
- Autodesk Revit 2020 or later
- pyRevit 4.8 or later
- 16 GB RAM minimum (32 GB recommended for large datasets)

### Installation Steps

1. **Install pyRevit** (if not already installed):
   - Download from [pyRevit GitHub](https://github.com/eirannejad/pyRevit/releases)
   - Run the installer as Administrator
   - Restart Revit after installation

2. **Install the Plugin**:
   ```cmd
   python install.py
   ```
   Or manually copy the `ImportPointCloudRevit` folder to:
   `%APPDATA%\pyRevit\Extensions\`

3. **Verify Installation**:
   - Restart Revit
   - Look for the "Point Cloud Tools" tab in the Revit ribbon
   - The tab should contain "Import Point Cloud", "Manage Point Clouds", and "Display Settings" buttons

📋 **Detailed Installation Guide**: See [INSTALLATION.md](INSTALLATION.md) for complete setup instructions and troubleshooting.

## Usage

### Importing Point Clouds

1. **Open Revit** and create or open a project
2. **Click "Import Point Cloud"** in the Point Cloud Tools ribbon tab
3. **Select File**: Browse and select your point cloud file
4. **Configure Settings**:
   - **Density Reduction**: Adjust to reduce point count for better performance
   - **Coordinate System**: Choose to convert to Revit coordinates or keep original
   - **Workset Name**: Specify workset for the point cloud (workshared projects only)
   - **Positioning**: Choose how to position the point cloud in the model
5. **Click Import** to start the process
6. **Monitor Progress**: Track import progress and cancel if needed

### Managing Point Clouds

1. **Click "Manage Point Clouds"** to view all imported point clouds
2. **Available Actions**:
   - Toggle visibility of individual point clouds
   - Delete point clouds from the project
   - View point cloud properties and statistics

### Display Settings

1. **Click "Display Settings"** to configure point cloud appearance
2. **Adjust Settings**:
   - **Point Size**: Control the size of individual points
   - **Color Scheme**: Choose RGB, intensity, elevation, or single color
   - **Transparency**: Adjust opacity of point clouds
   - **Additional Options**: Bounding box display, adaptive quality

## Supported File Formats

| Format | Extension | Description | Status |
|--------|-----------|-------------|---------|
| E57 | .e57 | ASTM E57 standard format | ✅ Supported |
| LAS | .las | LiDAR data format | ✅ Supported |
| LAZ | .laz | Compressed LAS format | ✅ Supported |
| XYZ | .xyz | Simple text format | ✅ Supported |
| PTS | .pts | Point cloud text format | ✅ Supported |

## Performance Guidelines

### File Size Recommendations
- **Target**: Files up to 500MB (typical scanner output)
- **Maximum**: 2GB (with performance warnings)
- **Memory Usage**: Peak usage typically 3x file size

### Processing Time Expectations
- **100MB E57 file**: 1-3 minutes
- **100MB LAS file**: 30-90 seconds
- **Progress updates**: Every 5 seconds
- **UI responsiveness**: Maintained during 90% of import time

### Optimization Tips
1. **Use density reduction** for files larger than 200MB
2. **Apply bounding box filtering** to import only relevant areas
3. **Close unnecessary views** during import to improve performance
4. **Use SSD storage** for significantly better performance
5. **Ensure adequate RAM** (32GB recommended for large files)

## Troubleshooting

### Common Issues

**Import fails with "No parser available"**
- Verify file format is supported
- Check file is not corrupted
- Ensure file extension matches actual format

**Import is very slow**
- Enable density reduction
- Check available system memory
- Verify file is on local storage (not network drive)

**Point cloud not visible after import**
- Check current view type (point clouds hidden in non-3D views by default)
- Verify workset visibility settings
- Use "Manage Point Clouds" to toggle visibility

**Out of memory errors**
- Reduce density reduction percentage
- Close other applications
- Try importing smaller sections using bounding box filtering

### Log Files

The plugin creates log files in your system's temporary directory:
- **Location**: `%TEMP%\point_cloud_importer_YYYYMMDD.log`
- **Content**: Detailed import progress, errors, and debugging information
- **Retention**: Logs older than 7 days are automatically cleaned up

## Technical Architecture

### Development Stack
- **Framework**: pyRevit (Python-based Revit add-in framework)
- **Language**: Python 3.7+ (IronPython compatible)
- **UI Framework**: WPF through pyRevit's wpf module

### Key Dependencies
- **laspy**: For LAS/LAZ format support
- **pye57**: For E57 format support (via subprocess)
- **numpy**: For numerical operations (IronPython compatible subset)

### Architecture Components
- **File Parsers**: Modular parsers for each supported format
- **Point Processor**: Handles density reduction, filtering, and coordinate transformation
- **External Event Handler**: Manages background processing
- **Workset Manager**: Handles Revit workset operations
- **UI Components**: WPF dialogs for user interaction

## Contributing

### Development Setup
1. Clone the repository
2. Install pyRevit development environment
3. Set up Python development tools
4. Run tests using the included test framework

### Code Structure
```
ImportPointCloudRevit/
├── extension.json              # Extension metadata
├── PointCloudTools.tab/        # Ribbon interface
├── lib/                        # Core functionality
│   ├── file_parsers/          # Format-specific parsers
│   ├── ui/                    # User interface components
│   └── utils/                 # Utility modules
└── resources/                 # Icons and XAML files
```

### Testing
- Unit tests for file parsers
- Integration tests with sample files
- Performance benchmarks
- UI automation tests

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

- **Issues**: Report bugs and feature requests on GitHub
- **Documentation**: Additional documentation available in the `/docs` folder
- **Community**: Join discussions in the project's GitHub Discussions

## Changelog

### Version 1.0.0
- Initial release
- Support for E57, LAS, LAZ, XYZ, and PTS formats
- Basic import functionality with progress tracking
- Workset management and display controls
- Background processing support
