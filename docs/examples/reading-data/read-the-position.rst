.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that reads the measured TCP
                 position once with cRobT, then continuously with startCRobT and stopCRobT.

Read the Position
=================

This example reads the measured position of the TCP, once and then continuously.

The program does the following:

1. Connects to the controller.
2. Reads the position of the TCP with ``cRobT()``.
3. Starts a continuous read with ``startCRobT()``.
4. Prints the newest reading once per second, for 3 s.
5. Stops the continuous read with ``stopCRobT()``.

.. note::

   This example does not move the robot.

Replace the placeholders, such as ``<robot-ip>``, as in :doc:`../../getting-started/quick-start`.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         //========================================================================
         // Copyright 2026 ABB Robotics
         // SPDX-License-Identifier: Apache-2.0
         //========================================================================

         #include <chrono>
         #include <iostream>
         #include <thread>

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

           // Read the position of the TCP once.
           const rd::Pose pose = robot.cRobT(rd::tool0, rd::wobj0).pose;

           // Print the position.
           std::cout << "X [m]: " << pose.x << std::endl;
           std::cout << "Y [m]: " << pose.y << std::endl;
           std::cout << "Z [m]: " << pose.z << std::endl;

           // Start a continuous read, and wait for its first reading.
           auto read = robot.startCRobT(rd::tool0, rd::wobj0);
           read.wait_for_active();

           // Print the newest reading once per second, for 3 s.
           for (int i = 0; i < 3; ++i)
           {
             std::this_thread::sleep_for(std::chrono::seconds(1));

             const rd::Pose current = read.current().pose;
             std::cout << "X [m]: " << current.x << std::endl;
             std::cout << "Y [m]: " << current.y << std::endl;
             std::cout << "Z [m]: " << current.z << std::endl;
           }

           // Stop the continuous read.
           robot.stopCRobT(read);
           read.get();
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # =========================================================================
         # Copyright 2026 ABB Robotics
         # SPDX-License-Identifier: Apache-2.0
         # =========================================================================

         import time

         import pyomnicore_robotdriver as rd

         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Read the position of the TCP once.
         pose = robot.c_rob_t(rd.tool0, rd.wobj0).pose

         # Print the position.
         print(f"X [m]: {pose.x}")
         print(f"Y [m]: {pose.y}")
         print(f"Z [m]: {pose.z}")

         # Start a continuous read, and wait for its first reading.
         read = robot.start_c_rob_t(rd.tool0, rd.wobj0)
         read.wait_for_active()

         # Print the newest reading once per second, for 3 s.
         for _ in range(3):
             time.sleep(1)

             current = read.current().pose
             print(f"X [m]: {current.x}")
             print(f"Y [m]: {current.y}")
             print(f"Z [m]: {current.z}")

         # Stop the continuous read.
         robot.stop_c_rob_t(read)
         read.result()
