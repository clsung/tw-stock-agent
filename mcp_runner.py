"""
Fast-start wrapper: responds to MCP initialize before heavy imports.
The mcp_server module is imported lazily after the event loop starts.
"""
import sys
import os

# Set working directory to the project root
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Now import and run the actual server
import mcp_server
mcp_server.mcp.run()
