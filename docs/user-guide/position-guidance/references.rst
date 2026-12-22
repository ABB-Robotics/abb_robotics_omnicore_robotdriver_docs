.. meta::
   :description: The references of Position Guidance in OmniCore™ RobotDriver: what joint and pose
                 references hold, their units and frame, and how to start from the measured
                 position.

Guidance References
===================

A reference is the position that the robot is to have at this moment, and its velocity at that
position.

Set the velocity of a reference, as well as its position. Without it, the robot lags behind a
moving reference. See :ref:`guidance-tuning`.

.. note::

   Setting a reference while the status is **Stopped**, or after Position Guidance has ended, throws
   ``InvalidCallError``. See :doc:`lifecycle`.

Starting From the Measured Position
-----------------------------------

The robot remains stationary after Position Guidance starts, until the external application sets
the first reference. Until then, OmniCore™ RobotDriver replies to the controller with the measured
position.

.. warning::

   Base the first reference on the measured position of the robot. If the first reference is far
   from the robot, the robot jumps towards it as fast as the limits allow.

Reference Types
---------------

Joint guidance takes joint references, and pose guidance takes pose references.

.. list-table::
   :header-rows: 1
   :widths: 18 41 41
   :class: wrap

   * -
     - Joint reference
     - Pose reference
   * - Position
     - Positions of the joints, in rad, and of the external axes, in m or rad
     - Pose of ``tool0``, in m, with a scalar-first quaternion
   * - Velocity
     - Velocities of the joints, in rad/s, and of the external axes, in m/s or rad/s
     - Linear velocity of ``tool0``, in m/s, and angular velocity, in rad/s
   * - Frame
     - None
     - The frame set when Position Guidance is activated, by default the world coordinate system.

Joint Reference
^^^^^^^^^^^^^^^

The external axes are unused by default, so they are not commanded unless they are set. An axis set
to 0 moves to its calibration position.

The following example sets a joint reference, with J1 at 0.5 rad, turning at 0.1 rad/s:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // The joint positions, and the velocity of J1 as feed-forward.
         rd::GuidanceJointReference reference;
         reference.robot_joint_positions = {0.5f, 0.0f, 0.0f, 0.0f, 1.5708f, 0.0f};
         reference.robot_joint_velocities.J1 = 0.1f;

         // guidance is the JointGuidance that activateJointGuidance() returned.
         guidance.setReference(reference);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         # The joint positions, and the velocity of J1 as feed-forward.
         reference = rd.GuidanceJointReference()
         reference.robot_joint_positions = rd.RobotJointPositions(0.5, 0.0, 0.0, 0.0, 1.5708, 0.0)
         reference.robot_joint_velocities.J1 = 0.1

         # guidance is the JointGuidance that activate_joint_guidance() returned.
         guidance.set_reference(reference)

Pose Reference
^^^^^^^^^^^^^^

The velocity of a pose reference is sent only when it is marked as set. Otherwise, the reference
has a velocity of zero, which opposes a moving pose.

The following example sets a pose reference, with a velocity of 0.05 m/s along the x axis:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // The pose of tool0, and its velocity as feed-forward.
         rd::GuidancePoseReference reference;
         reference.pose = {0.5f, 0.0f, 0.6f, 0.0f, 0.0f, 1.0f, 0.0f};
         reference.velocity.linear_x = 0.05f;
         reference.has_velocity = true;

         // guidance is the PoseGuidance that activatePoseGuidance() returned.
         guidance.setReference(reference);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         # The pose of tool0, and its velocity as feed-forward.
         reference = rd.GuidancePoseReference()
         reference.pose = rd.Pose(0.5, 0.0, 0.6, 0.0, 0.0, 1.0, 0.0)
         reference.velocity.linear_x = 0.05
         reference.has_velocity = True

         # guidance is the PoseGuidance that activate_pose_guidance() returned.
         guidance.set_reference(reference)
