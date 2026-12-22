.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that catches connection
                 failures by cause, and reads the diagnostics of a command that the controller
                 rejects.

Connection and Command Errors
=============================

This example handles a failed connection and a failed command.

The program does the following:

1. Connects to the controller, and catches each kind of connection failure.
2. Submits a move with a TCP speed of zero using ``asyncMoveL()`` (``async_move_l()`` in Python).
3. Catches ``CommandError``, and prints the error code and text.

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

         #include <iostream>

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         int main()
         {
           rd::ConnectionConfig config;
           config.ip_address = "<robot-ip>";
           config.certificate_store_path = "<path-to-certs>";

           // Connect, and handle each connection failure by its cause.
           rd::Robot robot;
           try
           {
             robot.connect(config, "<username>", "<password>");
           }
           catch (const rd::AuthenticationError& e)
           {
             std::cerr << "Check the username and password: " << e.what() << std::endl;
             return 1;
           }
           catch (const rd::ControllerUnreachableError& e)
           {
             std::cerr << "Check the address, the ports and the firewall: " << e.what() << std::endl;
             return 1;
           }
           catch (const rd::ConnectionException& e)
           {
             std::cerr << "Connection failed: " << e.what() << std::endl;
             return 1;
           }

           // A speed with a TCP component of zero, which the controller rejects.
           rd::Speed zero_speed = rd::v100;
           zero_speed.tcp = 0.0f;

           // Move to the current position, so the robot does not move.
           const rd::RobTarget here = robot.cRobT();
           auto move = robot.asyncMoveL(here, zero_speed);

           // Wait for the move, and print the diagnostics when it fails.
           try
           {
             move.get();
           }
           catch (const rd::CommandError& e)
           {
             std::cerr << "Move failed: " << e.what() << std::endl;
             if (const auto& diagnostics = e.getDiagnostics())
             {
               std::cerr << diagnostics->code << " " << diagnostics->text << std::endl;
             }
             return 1;
           }
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # =========================================================================
         # Copyright 2026 ABB Robotics
         # SPDX-License-Identifier: Apache-2.0
         # =========================================================================

         import sys

         import pyomnicore_robotdriver as rd

         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         # Connect, and handle each connection failure by its cause.
         robot = rd.Robot()
         try:
             robot.connect(config, "<username>", "<password>")
         except rd.AuthenticationError as e:
             sys.exit(f"Check the username and password: {e}")
         except rd.ControllerUnreachableError as e:
             sys.exit(f"Check the address, the ports and the firewall: {e}")
         except rd.ConnectionException as e:
             sys.exit(f"Connection failed: {e}")

         # A speed with a TCP component of zero, which the controller rejects.
         v100 = rd.v100
         zero_speed = rd.Speed(
             0.0, v100.orientation, v100.linear_external_axes, v100.rotational_external_axes
         )

         # Move to the current position, so the robot does not move.
         here = robot.c_rob_t()
         move = robot.async_move_l(here, zero_speed)

         # Wait for the move, and print the diagnostics when it fails.
         try:
             move.result()
         except rd.CommandError as e:
             diagnostics = move.get_diagnostics()
             if diagnostics is not None:
                 sys.exit(f"Move failed: {diagnostics.code} {diagnostics.text}")
             sys.exit(f"Move failed: {e}")
