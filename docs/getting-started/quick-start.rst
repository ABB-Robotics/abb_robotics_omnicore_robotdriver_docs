.. meta::
   :description: Write and run a first OmniCore™ RobotDriver program in C++ or Python: connect to
                 the controller, move the robot and disconnect.

Quick Start
===========

This first program connects to the controller, moves the robot 100 mm up and back, and
disconnects.

Before You Start
----------------

* Install RobotDriver, as described in :doc:`installation/cpp` or :doc:`installation/python`.
* Set up the controller, as described in :doc:`system-setup/index`.
* On the FlexPendant, select automatic mode, switch the motors on and start the RAPID program.

Write and Run the Program
-------------------------

Replace the placeholders, such as ``<robot-ip>``, with the values for the controller.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      Save this program as ``main.cpp``:

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         int main()
         {
           // Connect to the controller.
           rd::ConnectionConfig config;
           config.ip_address = "<robot-ip>";
           config.certificate_store_path = "<path-to-certs>";

           rd::Robot robot;
           robot.connect(config, "<username>", "<password>");

           // Read the current position of the TCP.
           const rd::RobTarget start = robot.cRobT();

           // Move 100 mm up.
           rd::RobTarget target = start;
           target.pose.z += 0.1;
           robot.moveL(target, rd::v100);

           // Move back to the start.
           robot.moveL(start, rd::v100);

           // The robot disconnects when it goes out of scope.
         }

      Add ``main.cpp`` to a CMake project that links RobotDriver, as described in
      :doc:`installation/cpp`.

      Then, in the project folder, build and run the program:

      .. tab-set::
         :sync-group: os

         .. tab-item:: Linux
            :sync: linux

            .. code-block:: bash

               cmake -S . -B build
               cmake --build build
               ./build/my_app

         .. tab-item:: Windows
            :sync: windows

            .. code-block:: powershell

               cmake -S . -B build -DCMAKE_PREFIX_PATH="<path>\omnicore_robotdriver"
               cmake --build build --config Release
               .\build\Release\my_app.exe

   .. tab-item:: Python
      :sync: python

      Save this program as ``quick_start.py``:

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Read the current position of the TCP.
         start = robot.c_rob_t()

         # Move 100 mm up.
         target = robot.c_rob_t()
         target.pose.z += 0.1
         robot.move_l(target, rd.v100)

         # Move back to the start.
         robot.move_l(start, rd.v100)

         # The robot disconnects when the program ends.

      In the virtual environment from :doc:`installation/python`, run the program:

      .. code-block:: bash

         python quick_start.py

If the connection fails, see :doc:`system-setup/controller` and :ref:`certificates-connection`.
