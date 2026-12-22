.. meta::
   :description: Install the OmniCore™ RobotDriver C++ library on Ubuntu or Windows, and link it
                 into a CMake project.

C++ Installation
================

This page covers installing OmniCore™ RobotDriver for C++, a CMake package named
``omnicore_robotdriver``, from a ``.deb`` package on Ubuntu or a ``.zip`` archive on Windows, and
linking it into a CMake project.

Download RobotDriver
--------------------

Check the supported platforms and versions in :doc:`../compatibility` before installing.

Extract the ZIP for your platform from the :ref:`ABB Library downloads <compatibility-downloads>`,
then open its ``cpp/`` folder.

Install RobotDriver
-------------------

.. tab-set::
   :sync-group: os

   .. tab-item:: Linux
      :sync: linux

      1. Install the build tools:

         .. code-block:: bash

            sudo apt install build-essential cmake

      2. Extract the package ZIP for your Ubuntu release and architecture into its own folder.
      3. From that folder, install the single ``.deb``:

         .. code-block:: bash

            sudo apt install ./omnicore-robotdriver_*.deb

         For example, Ubuntu 24.04 on amd64 uses the package ending in ``_noble_amd64.zip``.

   .. tab-item:: Windows
      :sync: windows

      1. Install Visual Studio 2022 with its C++ workload, which includes CMake.
      2. Extract ``omnicore_robotdriver-<version>-windows-x64-sdk.zip`` to a folder, ``<path>``.
      3. Add ``<path>\omnicore_robotdriver\bin`` to the ``PATH`` environment variable, so Windows
         finds the library's DLLs at run time.

Using the Library in Your Project
---------------------------------

1. Add the library to your ``CMakeLists.txt``. Its headers need C++17 or later:

   .. code-block:: cmake

      cmake_minimum_required(VERSION 3.16)
      project(my_app LANGUAGES CXX)

      set(CMAKE_CXX_STANDARD 17)
      set(CMAKE_CXX_STANDARD_REQUIRED ON)

      # Windows: use the release C++ runtime in every configuration, to match the library.
      set(CMAKE_MSVC_RUNTIME_LIBRARY "MultiThreadedDLL")

      find_package(omnicore_robotdriver REQUIRED)

      add_executable(my_app main.cpp)
      target_link_libraries(my_app PRIVATE omnicore_robotdriver::omnicore_robotdriver)

2. Configure and build:

   .. tab-set::
      :sync-group: os

      .. tab-item:: Linux
         :sync: linux

         .. code-block:: bash

            cd <your-project>
            cmake -S . -B build
            cmake --build build

      .. tab-item:: Windows
         :sync: windows

         Point CMake at ``<path>\omnicore_robotdriver`` with ``CMAKE_PREFIX_PATH``:

         .. code-block:: powershell

            cd <your-project>
            cmake -S . -B build -DCMAKE_PREFIX_PATH="<path>\omnicore_robotdriver"
            cmake --build build --config Release

         .. note::

            The archive contains a Release build of the library, which uses the release C++
            runtime. The ``CMAKE_MSVC_RUNTIME_LIBRARY`` line makes your project use the same
            runtime, so a Debug build still allows you to debug your own code. Without it, a Debug
            build uses the debug runtime and can crash when it exchanges C++ objects with the
            library.

Running the Examples
--------------------

The ``examples/`` folder in the extracted C++ package, beside the Debian package or Windows SDK
directory, contains the example source code. Use that extracted package folder as ``<path>`` below.

Set up the controller as in :doc:`../system-setup/index` before running one.

1. Build the examples in a separate folder, ``<build-folder>``:

   .. tab-set::
      :sync-group: os

      .. tab-item:: Linux
         :sync: linux

         .. code-block:: bash

            cmake -S <path>/examples -B <build-folder>
            cmake --build <build-folder>

      .. tab-item:: Windows
         :sync: windows

         Build the Release configuration, which uses the same C++ runtime as the library:

         .. code-block:: powershell

            cmake -S <path>\examples -B <build-folder> `
                  -DCMAKE_PREFIX_PATH="<path>\omnicore_robotdriver"
            cmake --build <build-folder> --config Release

2. Set the username and password of a user on the controller:

   .. tab-set::
      :sync-group: os

      .. tab-item:: Linux
         :sync: linux

         .. code-block:: bash

            export OMNICORE_USERNAME=<username>
            export OMNICORE_PASSWORD=<password>

      .. tab-item:: Windows
         :sync: windows

         .. code-block:: powershell

            $env:OMNICORE_USERNAME = "<username>"
            $env:OMNICORE_PASSWORD = "<password>"

3. Run an example:

   .. tab-set::
      :sync-group: os

      .. tab-item:: Linux
         :sync: linux

         .. code-block:: bash

            <build-folder>/state/get_state <robot-ip> <path-to-certs> <egmc-port>

      .. tab-item:: Windows
         :sync: windows

         .. code-block:: powershell

            <build-folder>\bin\Release\state_get_state.exe <robot-ip> <path-to-certs> <egmc-port>

.. tip::

   For a Virtual Controller, also set ``OMNICORE_RWS_PORT`` to its RWS port. See
   :doc:`../system-setup/virtual-controller`.
