# Point Cloud Importer - Installation Guide

This guide will help you install the Point Cloud Importer plugin for Revit using pyRevit.

## Prerequisites

### 1. Install pyRevit

If pyRevit is not already installed:

1. **Download pyRevit**:
   - Go to [pyRevit GitHub Releases](https://github.com/eirannejad/pyRevit/releases)
   - Download the latest installer (e.g., `pyRevit_4.8.16.24121_signed.exe`)

2. **Install pyRevit**:
   - Run the installer as Administrator
   - Follow the installation wizard
   - Restart Revit after installation

3. **Verify pyRevit Installation**:
   - Open Revit
   - You should see pyRevit tabs in the ribbon (pyRevit, Extensions, etc.)

### 2. Check pyRevit Extensions Directory

pyRevit extensions are typically stored in:
- `%APPDATA%\pyRevit\Extensions` (most common)
- `C:\Users\[Username]\AppData\Roaming\pyRevit\Extensions`

## Installation Methods

### Method 1: Automatic Installation (Recommended)

1. **Run the Installation Script**:
   ```cmd
   python install.py
   ```

2. **Follow the prompts** - the script will:
   - Check for pyRevit installation
   - Find the extensions directory
   - Copy plugin files
   - Verify installation

### Method 2: Manual Installation

1. **Locate pyRevit Extensions Directory**:
   - Open File Explorer
   - Navigate to `%APPDATA%\pyRevit\Extensions`
   - If the folder doesn't exist, create it

2. **Copy Plugin Files**:
   - Copy the entire `ImportPointCloudRevit.extension` folder to the Extensions directory
   - The final path should be: `%APPDATA%\pyRevit\Extensions\ImportPointCloudRevit.extension`

3. **Verify Structure**:
   ```
   %APPDATA%\pyRevit\Extensions\ImportPointCloudRevit.extension\
   ├── PointCloudTools.tab\
   │   ├── bundle.yaml
   │   ├── Import.panel\
   │   │   ├── bundle.yaml
   │   │   ├── ImportPointCloud.pushbutton\
   │   │   └── ManagePointClouds.pushbutton\
   │   └── Display.panel\
   │       ├── bundle.yaml
   │       └── DisplaySettings.pushbutton\
   ├── lib\
   └── resources\
   ```

### Method 3: Using pyRevit CLI (Advanced)

If you have pyRevit CLI installed:

```cmd
pyrevit extend ui ImportPointCloudRevit https://github.com/your-repo/ImportPointCloudRevit.git
```

## Post-Installation Steps

### 1. Restart Revit

- Close Revit completely
- Restart Revit
- pyRevit will automatically load the new extension

### 2. Verify Installation

1. **Check for the Tab**:
   - Look for "Point Cloud Tools" tab in the Revit ribbon
   - The tab should contain three buttons:
     - Import Point Cloud
     - Manage Point Clouds  
     - Display Settings

2. **Test the Plugin**:
   - Click "Import Point Cloud"
   - The import dialog should open
   - If you see the dialog, installation was successful!

## Troubleshooting

### Plugin Tab Not Visible

**Problem**: "Point Cloud Tools" tab doesn't appear in Revit ribbon

**Solutions**:

1. **Check pyRevit is Loaded**:
   - Look for pyRevit tabs in the ribbon
   - If missing, pyRevit isn't loaded properly

2. **Reload pyRevit**:
   - In Revit, go to pyRevit tab → Settings → Reload pyRevit
   - Or restart Revit

3. **Check File Structure**:
   - Verify the plugin is in the correct Extensions directory
   - Ensure `bundle.yaml` exists in `PointCloudTools.bundle`

4. **Check pyRevit Console**:
   - Go to pyRevit tab → Settings → Console
   - Look for error messages related to ImportPointCloudRevit

### Permission Issues

**Problem**: Installation fails due to permission errors

**Solutions**:
- Run Command Prompt as Administrator
- Ensure you have write access to the Extensions directory
- Check if antivirus is blocking the installation

### Missing Dependencies

**Problem**: Import fails with library errors

**Solutions**:

1. **Install Optional Libraries**:
   ```cmd
   pip install laspy
   pip install pye57
   ```

2. **Check Python Environment**:
   - pyRevit uses IronPython
   - Some libraries may need CPython (handled via subprocess)

### Plugin Buttons Don't Work

**Problem**: Buttons appear but clicking them does nothing or shows errors

**Solutions**:

1. **Check pyRevit Console**:
   - Look for Python errors
   - Common issues: import errors, path problems

2. **Verify File Permissions**:
   - Ensure all plugin files are readable
   - Check that Python scripts have correct permissions

3. **Update pyRevit**:
   - Ensure you're using pyRevit 4.8 or later
   - Update if necessary

## Advanced Configuration

### Custom Extensions Directory

If you want to use a custom extensions directory:

1. **Set Environment Variable**:
   ```cmd
   set PYREVIT_EXTENSIONS_PATH=C:\Your\Custom\Path
   ```

2. **Or use pyRevit Settings**:
   - pyRevit tab → Settings → Settings
   - Change Extensions Search Path

### Development Mode

For development and testing:

1. **Enable Developer Mode**:
   - pyRevit tab → Settings → Settings
   - Check "Load Beta Tools"

2. **Use Reload Button**:
   - pyRevit tab → Reload (to reload after code changes)

## Uninstallation

### Automatic Uninstallation

```cmd
python install.py uninstall
```

### Manual Uninstallation

1. Delete the plugin folder:
   ```
   %APPDATA%\pyRevit\Extensions\ImportPointCloudRevit
   ```

2. Restart Revit

## Support

If you encounter issues:

1. **Check the Console**: pyRevit tab → Settings → Console
2. **Review Logs**: Look for error messages
3. **Check Documentation**: README.md for detailed usage
4. **Report Issues**: Create an issue with error details

## Version Compatibility

- **Revit**: 2020, 2021, 2022, 2023, 2024, 2025
- **pyRevit**: 4.8 or later
- **Python**: IronPython 2.7 (included with pyRevit)
- **Windows**: Windows 10/11

## Next Steps

After successful installation:

1. **Read the User Guide**: See README.md for usage instructions
2. **Try Sample Files**: Test with small point cloud files first
3. **Configure Settings**: Adjust default settings as needed
4. **Explore Features**: Try all three main functions (Import, Manage, Display)
