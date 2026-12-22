.. meta::
   :description: Position Guidance in OmniCore™ RobotDriver: low-level motion control that streams
                 joint or pose references and bypasses the path planner of the controller.

Position Guidance
=================

Position Guidance is low-level motion control. With Position Guidance, the external application
streams references to the controller over UDP, which the robot follows on every control cycle. It
bypasses the path planner of the controller, so the sequence of references defines the motion.

Position Guidance is used, for example:

* To place an object at a position that a sensor identifies.
* To pick parts from a bin, as a vision system locates them.
* To follow a moving target with visual servoing.

.. figure:: ../../_static/img/position-guidance-loop.svg
   :alt: Steps 1 to 5. Every 4 ms, the Robot Controller sends the measured position over UDP to
         RobotDriver. The external application receives it with waitForNextFeedback(), and answers
         with a reference that it sets in RobotDriver. RobotDriver replies to the controller with
         that reference. In the controller, the difference between the reference position and the
         measured position passes through a position gain, the reference velocity is added as
         feed-forward, and a low-pass filter smooths the result for motion control, which moves
         the robot.
   :width: 100%
   :align: center

   The control loop of Position Guidance.

1. On every control cycle, normally every 4 ms, the controller sends the measured position over UDP.
2. ``guidance.waitForNextFeedback()`` returns the measured position to the external application.
3. The external application calculates a reference from it, a position and the velocity at that
   position, and sets it.
4. RobotDriver replies to the controller with that reference.
5. The controller multiplies the difference between the reference position and the measured
   position by the position gain, adds the reference velocity, and filters the result. Motion
   control then moves the robot.

After ``waitForNextFeedback()`` returns, call ``setReference()`` on the same thread.
RobotDriver waits up to a provisional **2 ms from packet receipt** for that reference, then replies
with the latest buffered reference.

.. rubric:: A Simple Streaming Example

This simple example moves joint J1 back and forth around its start position for one second.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <chrono>
         #include <cmath>
         #include <stdexcept>

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // Start from the measured joint positions.
         const auto feedback = robot.waitForFeedback(std::chrono::milliseconds(500));
         if (!feedback)
         {
           throw std::runtime_error("No feedback received.");
         }
         const rd::RobotJointPositions start = feedback->joints.robot_joint_positions;

         // Activate joint guidance, and ramp it in.
         rd::JointGuidance guidance = robot.activateJointGuidance();
         guidance.run();

         // One reference per control cycle: a sine on J1, with its velocity.
         const float omega = 2.0f * 3.14159265f;
         for (int cycle = 0; cycle < 250; ++cycle)
         {
           // Wait for the measured position, and answer it with the next reference.
           if (!guidance.waitForNextFeedback(std::chrono::milliseconds(100)))
           {
             throw std::runtime_error("Timed out waiting for guidance feedback.");
           }
           const float t = cycle * 0.004f;

           rd::GuidanceJointReference reference;
           reference.robot_joint_positions = start;
           reference.robot_joint_positions.J1 += 0.05f * std::sin(omega * t);
           reference.robot_joint_velocities.J1 = 0.05f * omega * std::cos(omega * t);

           guidance.setReference(reference);
         }

         guidance.stop();

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import math

         import pyomnicore_robotdriver as rd

         # Start from the measured joint positions.
         feedback = robot.wait_for_feedback(0.5)
         if feedback is None:
             raise RuntimeError("No feedback received.")
         start = feedback.joints.robot_joint_positions

         # Activate joint guidance, and ramp it in. Leaving the block stops guidance.
         with robot.activate_joint_guidance() as guidance:
             guidance.run()

             # One reference per control cycle: a sine on J1, with its velocity.
             omega = 2.0 * math.pi
             for cycle in range(250):
                 # Wait for the measured position, and answer it with the next reference.
                 if guidance.wait_for_next_feedback(0.1) is None:
                     raise RuntimeError("Timed out waiting for guidance feedback.")
                 t = cycle * 0.004

                 reference = rd.GuidanceJointReference()
                 reference.robot_joint_positions = start
                 reference.robot_joint_positions.J1 = start.J1 + 0.05 * math.sin(omega * t)
                 reference.robot_joint_velocities.J1 = 0.05 * omega * math.cos(omega * t)

                 guidance.set_reference(reference)

For the details, see :doc:`lifecycle` and :doc:`references`.

.. warning::

   Position Guidance bypasses the path planner of the controller. The robot follows the references
   directly, incorrect ones included, and reacts to them quickly. The external application must
   send smooth, continuous references. Test new motion in a Virtual Controller and at low speed
   first.

.. toctree::
   :maxdepth: 1
   :hidden:

   lifecycle
   references
   tuning

.. rubric:: Limitations

* Position Guidance uses fixed geometry equivalent to ``tool0`` and ``wobj0``. A custom tool, work
  object or load cannot be used.
* Guidance in a moving work object is not supported.
* Moves cannot run alongside guidance. No moves can be queued or active when guidance starts.
  Starting guidance during an active move can stop program execution and turn the motors off. See
  :doc:`../online-switching`.
* Only 6-axis robots and 4-axis palletizer robots are supported.
* Guidance does not plan a path between references. The external application generates every
  reference of the intended motion.
* A singular configuration can stop pose guidance with an error. Recovery can require jogging the
  robot away from the singularity before guidance is activated again.
* Motion supervision can behave differently during guidance. If it is triggered, resolve the cause,
  restart the RAPID program, then activate guidance again.

See also the :ref:`limitations that apply to every feature <limitations>`.
