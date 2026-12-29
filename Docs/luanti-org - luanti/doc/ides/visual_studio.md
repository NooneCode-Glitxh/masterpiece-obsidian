---
type: guide
from: "luanti-org/luanti"
source: "https://github.com/luanti-org/luanti/blob/HEAD/doc/ides/visual_studio.md"
licence: "LGPL 2.1 / CC BY-SA 3.0"
trust: project docs
made: build.py
---
# [Visual Studio](https://visualstudio.microsoft.com)

From the Visual Studio installer, you need to install the `Desktop development with C++` Workload. You need to make sure the `C++ CMake tools for Windows` component is included in the installation details panel.

You need to install [Vcpkg](https://vcpkg.io) and install Luanti dependencies as stated in the compilation documentation.

For the packages to be discoverable and used by Visual Studio, you need to run `vcpkg integrate install`.
