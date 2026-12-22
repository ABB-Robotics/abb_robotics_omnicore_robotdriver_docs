.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that reads the feedback from
                 the Position Stream, once and then from a callback on every packet.

Read Feedback
=============

This example reads the measured joint positions from the Position Stream, with a callback.

The program does the following:

1. Connects to the controller.
2. Waits for the first feedback packet with ``waitForFeedback()``.
3. Registers a callback with ``setFeedbackCallback()``, which runs for every packet.
4. For 3 s, prints the six joint positions once per second.
5. Clears the callback.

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

         int packets = 0;

         // Called for every feedback packet. Prints every 250th packet.
         void onFeedback(const rd::RobotFeedback& feedback)
         {
           if (packets % 250 == 0)
           {
             const rd::RobotJointPositions& joints = feedback.joints.robot_joint_positions;
             std::cout << "J1 [rad]: " << joints.J1 << std::endl;
             std::cout << "J2 [rad]: " << joints.J2 << std::endl;
             std::cout << "J3 [rad]: " << joints.J3 << std::endl;
             std::cout << "J4 [rad]: " << joints.J4 << std::endl;
             std::cout << "J5 [rad]: " << joints.J5 << std::endl;
             std::cout << "J6 [rad]: " << joints.J6 << std::endl;
           }
           ++packets;
         }

         int main()
         {
           // Connect to the controller.
           rd::ConnectionConfig config;
           config.ip_address = "<robot-ip>";
           config.certificate_store_path = "<path-to-certs>";

           rd::Robot robot;
           robot.connect(config, "<username>", "<password>");

           // Wait up to 1 s for the first feedback packet.
           if (!robot.waitForFeedback(std::chrono::seconds(1)))
           {
             std::cerr << "No feedback received within 1 s." << std::endl;
             return 1;
           }

           // Register the callback.
           robot.setFeedbackCallback(onFeedback);

           // Let the callback print for 3 s.
           std::this_thread::sleep_for(std::chrono::seconds(3));

           // Clear the callback.
           robot.setFeedbackCallback(nullptr);
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # =========================================================================
         # Copyright 2026 ABB Robotics
         # SPDX-License-Identifier: Apache-2.0
         # =========================================================================

         import sys
         import time

         import pyomnicore_robotdriver as rd

         packets = 0


         def on_feedback(feedback):
             """Called for every feedback packet. Prints every 250th packet."""
             global packets
             if packets % 250 == 0:
                 joints = feedback.joints.robot_joint_positions
                 print(f"J1 [rad]: {joints.J1}")
                 print(f"J2 [rad]: {joints.J2}")
                 print(f"J3 [rad]: {joints.J3}")
                 print(f"J4 [rad]: {joints.J4}")
                 print(f"J5 [rad]: {joints.J5}")
                 print(f"J6 [rad]: {joints.J6}")
             packets += 1


         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Wait up to 1 s for the first feedback packet.
         if robot.wait_for_feedback(1.0) is None:
             sys.exit("No feedback received within 1 s.")

         # Register the callback.
         robot.set_feedback_callback(on_feedback)

         # Let the callback print for 3 s.
         time.sleep(3)

         # Clear the callback.
         robot.set_feedback_callback(None)



.. tip::

   To read the latest packet without a callback, call ``getFeedback()``.
