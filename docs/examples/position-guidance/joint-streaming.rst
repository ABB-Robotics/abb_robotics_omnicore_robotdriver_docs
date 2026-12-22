.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that streams joint references
                 with Position Guidance, moving joints 1 and 3 together in a figure eight.

Joint Streaming
===============

This example streams joint references with Position Guidance. Joints 1 and 3 move together
in a figure eight, so the arm swings sideways while the wrist rises and falls, and returns to its
start.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/joint-streaming-poster.jpg"
            aria-label="A robot follows streamed joint references, so the tool traces an upright
                        figure eight twice and returns to its start.">
       <source src="../../_static/video/joint-streaming.mp4" type="video/mp4">
     </video>
     <figcaption>A joint reference is streamed every 4 ms.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Reads the start joint positions with ``waitForFeedback()``.
3. Activates joint guidance with ``activateJointGuidance()``, and starts it with ``run()``.
4. For 12 s, waits for each feedback packet with ``guidance.waitForNextFeedback()``, and answers it with a
   joint reference with ``setReference()``.
5. Stops guidance.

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
         #include <cmath>
         #include <iostream>

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         constexpr double kPi = 3.14159265358979323846;
         constexpr double kJ1Amplitude = 0.3;         // Sideways swing [rad]
         constexpr double kJ3Amplitude = 0.15;        // Wrist lift [rad]
         constexpr double kOmega = 2.0 * kPi / 6.0;  // One figure eight in 6 s [rad/s]

         int main()
         {
           // Connect to the controller.
           rd::ConnectionConfig config;
           config.ip_address = "<robot-ip>";
           config.certificate_store_path = "<path-to-certs>";

           rd::Robot robot;
           robot.connect(config, "<username>", "<password>");

           // Read the start joint positions.
           const auto feedback = robot.waitForFeedback(std::chrono::seconds(1));
           if (!feedback)
           {
             std::cerr << "No feedback received within 1 s." << std::endl;
             return 1;
           }
           const rd::RobotJointPositions start = feedback->joints.robot_joint_positions;

           // Raise the correction limits.
           rd::GuidanceConfig guidance_config;
           guidance_config.max_pos_deviation = kPi;          // 180 deg [rad]
           guidance_config.max_speed_deviation = kPi * 50.0 / 180.0;  // 50 deg/s [rad/s]

           // Activate guidance in joint mode, and start it.
           rd::JointGuidance guidance = robot.activateJointGuidance(guidance_config);
           guidance.run();

           // Stream one reference every 4 ms, for two figure eights in 12 s.
           for (int step = 0; step < 3000; ++step)
           {
             // Wait for the measured position, then answer it with the next reference.
             if (!guidance.waitForNextFeedback(std::chrono::milliseconds(100)))
             {
               std::cerr << "Timed out waiting for guidance feedback." << std::endl;
               return 1;
             }

             const double angle = kOmega * step * 0.004;

             // J3 moves twice as fast as J1, so the pair traces a figure eight.
             rd::GuidanceJointReference reference;
             reference.robot_joint_positions = start;
             reference.robot_joint_positions.J1 += kJ1Amplitude * std::sin(angle);
             reference.robot_joint_positions.J3 += kJ3Amplitude * std::sin(2.0 * angle);
             reference.robot_joint_velocities.J1 = kJ1Amplitude * kOmega * std::cos(angle);
             reference.robot_joint_velocities.J3 =
                 2.0 * kJ3Amplitude * kOmega * std::cos(2.0 * angle);

             guidance.setReference(reference);
           }

           // Stop guidance.
           guidance.stop();
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # =========================================================================
         # Copyright 2026 ABB Robotics
         # SPDX-License-Identifier: Apache-2.0
         # =========================================================================

         import math
         import sys

         import pyomnicore_robotdriver as rd

         J1_AMPLITUDE = 0.3  # Sideways swing [rad]
         J3_AMPLITUDE = 0.15  # Wrist lift [rad]
         OMEGA = 2.0 * math.pi / 6.0  # One figure eight in 6 s [rad/s]

         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Read the start joint positions.
         feedback = robot.wait_for_feedback(1.0)
         if feedback is None:
             sys.exit("No feedback received within 1 s.")
         start = feedback.joints.robot_joint_positions

         # Raise the correction limits.
         guidance_config = rd.GuidanceConfig()
         guidance_config.max_pos_deviation = math.radians(180.0)
         guidance_config.max_speed_deviation = math.radians(50.0)

         # Activate guidance in joint mode, and start it.
         guidance = robot.activate_joint_guidance(guidance_config)
         guidance.run()

         # Stream one reference every 4 ms, for two figure eights in 12 s.
         for step in range(3000):
             # Wait for the measured position, then answer it with the next reference.
             if guidance.wait_for_next_feedback(0.1) is None:
                 guidance.stop()
                 sys.exit("Timed out waiting for guidance feedback.")

             angle = OMEGA * step * 0.004

             # J3 moves twice as fast as J1, so the pair traces a figure eight.
             reference = rd.GuidanceJointReference()
             reference.robot_joint_positions = start
             reference.robot_joint_positions.J1 += J1_AMPLITUDE * math.sin(angle)
             reference.robot_joint_positions.J3 += J3_AMPLITUDE * math.sin(2.0 * angle)
             reference.robot_joint_velocities.J1 = J1_AMPLITUDE * OMEGA * math.cos(angle)
             reference.robot_joint_velocities.J3 = (
                 2.0 * J3_AMPLITUDE * OMEGA * math.cos(2.0 * angle)
             )

             guidance.set_reference(reference)

         # Stop guidance.
         guidance.stop()
