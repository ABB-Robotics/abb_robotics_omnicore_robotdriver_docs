.. meta::
   :description: Tuning Position Guidance in OmniCore™ RobotDriver: the control loop of the
                 controller, the position gain, the filter, and the limits set at activation.

.. _guidance-tuning:

Tuning
======

Tuning sets how the controller follows the references: how strongly it corrects the position, how
fast the correction may move the robot, and how much the correction is smoothed.

The Control Loop
----------------

On every control cycle, the controller turns the reference into a speed for the joints:

.. math::

   speed = k \cdot (pos_{ref} - pos) + speed_{ref}

.. list-table::
   :header-rows: 1
   :widths: 24 22 54
   :class: wrap

   * - Term
     - Name
     - Meaning
   * - :math:`pos_{ref} - pos`
     - Position error
     - How far the robot is from the reference.
   * - :math:`k`
     - Position gain
     - How strongly the controller pulls the robot towards the reference. A higher gain responds
       faster.
   * - :math:`speed_{ref}`
     - Feed-forward
     - The velocity of the reference.

The speed then passes through a **low-pass filter**, which smooths it before it reaches motion
control.

.. tip::

   For a diagram of the control loop, see :doc:`index`.

Without the velocity, the feed-forward is zero. While the reference position moves, the position
correction alone has to pull the robot along, and the robot lags behind the reference.

Guidance Limits
---------------

The limits are set when Position Guidance is activated, and stay until the next activation. A
limit that is not set keeps the default of the controller.

.. list-table::
   :header-rows: 1
   :widths: 26 18 56
   :class: wrap

   * - Limit
     - Default
     - Meaning
   * - Position deviation
     - 17.45 rad
     - Largest distance that a joint may move from where guidance started.
   * - Speed deviation
     - 0.017 rad/s
     - Largest speed that guidance may add to a joint. If one joint reaches it, every joint is
       slowed by the same ratio.
   * - Filter bandwidth
     - 20 Hz
     - Bandwidth of the low-pass filter.
   * - Gain factor
     - 1
     - Factor on the default position gain of 10, which gives :math:`k`. Greater than 0, and at
       most 1.

.. important::

   The default speed deviation of 0.017 rad/s throttles most streamed motion. Raise it for the
   application, up to the recommended maximum of 0.87 rad/s.

.. warning::

   A filter bandwidth that is too low or too high can result in unpredictable movement.

The following example raises the speed deviation when it activates guidance:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // Let guidance add up to 0.5 rad/s to each joint. The other limits keep their defaults.
         rd::GuidanceConfig config;
         config.max_speed_deviation = 0.5;

         rd::JointGuidance guidance = robot.activateJointGuidance(config);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         # Let guidance add up to 0.5 rad/s to each joint. The other limits keep their defaults.
         config = rd.GuidanceConfig()
         config.max_speed_deviation = 0.5

         guidance = robot.activate_joint_guidance(config)

.. note::

   Guidance corrects every joint, or every direction of a pose. To keep a joint or a direction
   still, keep its value constant in every reference.
