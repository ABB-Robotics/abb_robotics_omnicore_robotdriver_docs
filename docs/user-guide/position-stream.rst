.. meta::
   :description: Position Stream in OmniCore™ RobotDriver: the position of the robot that the
                 controller sends on every control cycle, and how to read it.

Position Stream
===============

Position Stream sends the measured position of the robot from the controller to OmniCore™
RobotDriver over UDP, on every control cycle, normally every 4 ms. RobotDriver starts the stream
when it connects and stops it when it disconnects. The stream runs alongside Command Stream and
Position Guidance.

Position Stream is used, for example:

* To monitor and log the position of the robot.
* To calculate the next reference for Position Guidance.

Feedback Message
----------------

Each feedback message holds:

.. code-block:: text

   RobotFeedback
   ├── info
   │   ├── sequence_number
   │   ├── source_timestamp          [µs]
   │   └── received_timestamp
   ├── joints
   │   ├── robot_joint_positions     [rad]
   │   ├── robot_joint_velocities    [rad/s]
   │   ├── robot_joint_torques       [Nm]
   │   ├── external_axis_positions   [m or rad]
   │   └── external_axis_velocities  [m/s or rad/s]
   ├── pose
   │   ├── tcp                       [m]
   │   ├── frame
   │   └── has_tcp
   └── guidance_status

.. list-table::
   :header-rows: 1
   :widths: 28 72
   :width: 100%
   :class: wrap

   * - Field
     - Description
   * - ``sequence_number``
     - Set by the controller. Restarts when the stream restarts.
   * - ``source_timestamp``
     - Controller clock when the packet was sent.
   * - ``received_timestamp``
     - Clock of the external computer when RobotDriver received the packet.
   * - ``robot_joint_positions``
     - Measured position of joints J1 to J6.
   * - ``robot_joint_velocities``
     - Measured velocity of joints J1 to J6.
   * - ``robot_joint_torques``
     - Measured torque of joints J1 to J6.
   * - ``external_axis_positions``
     - Measured position of each external axis, linear or rotating. An axis that no active
       mechanical unit uses reads as unused.
   * - ``external_axis_velocities``
     - Measured velocity of each external axis.
   * - ``tcp``
     - Pose of ``tool0`` in ``wobj0``, with a quaternion: the flange of the robot, relative to the
       world frame. It does not depend on the tool and the work object of the moves, or on the
       frame of Position Guidance.
   * - ``frame``
     - Frame that the pose is expressed in.
   * - ``has_tcp``
     - False for a mechanical unit with no TCP.
   * - ``guidance_status``
     - Status of Position Guidance. See :doc:`position-guidance/lifecycle`.

Receiving the Feedback
----------------------

RobotDriver keeps the latest feedback. A client receives it in one of three ways:

* **Read**: Read the latest feedback at any time, without waiting.
* **Wait**: Wait for the next feedback, for example to pace a Position Guidance loop. See
  :doc:`position-guidance/index`.
* **Callback**: Register a callback, which is called with every feedback.

.. note::

   When the feedback arrives depends on the network, and on how fast the client handles it. Use the
   high-priority network of the controller.
