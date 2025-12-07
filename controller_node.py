#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import time
import numpy as np
from typing import Dict, List, Optional

class UR3ControllerNode(Node):
    def __init__(self):
        super().__init__('ur3_controller_node')
        self.get_logger().info('UR3 Controller Node initialized')
        
        # Initialize state tracking
        self.current_pose = None
        self.joint_angles = None
        self.held_object = None
        self.is_moving = False
        self.object_poses = {}
        
        # Safe heights and offsets (in cm)
        self.SAFE_HEIGHT = 15.0
        self.PICKUP_OFFSET = 5.0
        self.DROP_HEIGHT = 10.0
        self.HOME_POSITION = [30.62, 13.07, 35.81]
        
    # ==================== UTILITY FUNCTIONS ====================
    
    def update_state(self):
        """Update robot state from FalconSim"""
        # This would interface with actual ROS2 topics
        # Placeholder for actual implementation
        pass
    
    def send_ik_goal(self, x: float, y: float, z: float, orientation: Optional[List[float]] = None):
        """Send inverse kinematics goal to arm"""
        self.get_logger().info(f'Moving to position: ({x}, {y}, {z})')
        # Actual ROS2 message publishing would go here
        # For now, simulate the action
        time.sleep(0.5)  # Simulate movement time
        self.current_pose = [x, y, z]
        
    def set_gripper_state(self, state: str):
        """Control gripper - 'grab' or 'release'"""
        self.get_logger().info(f'Setting gripper to: {state}')
        # Actual gripper control would go here
        time.sleep(0.3)
        
    def wait_until_motion_complete(self):
        """Wait for arm to finish current movement"""
        while self.is_moving:
            time.sleep(0.1)
            self.update_state()
    
    # ==================== BASIC TOOL IMPLEMENTATIONS ====================
    
    def get_object_pose(self, object_name: str) -> Dict:
        """Get pose of an object in the workspace"""
        self.update_state()
        if object_name in self.object_poses:
            pose = self.object_poses[object_name]
            self.get_logger().info(f'Object {object_name} found at {pose}')
            return {
                "success": True,
                "pose": pose,
                "message": f"Object {object_name} located"
            }
        else:
            self.get_logger().warn(f'Object {object_name} not found')
            return {
                "success": False,
                "pose": None,
                "message": f"Object {object_name} not found in workspace"
            }
    
    def move_to_position(self, x: float, y: float, z: float, 
                        orientation: Optional[List[float]] = None) -> Dict:
        """Move end effector to absolute position"""
        try:
            self.send_ik_goal(x, y, z, orientation)
            self.wait_until_motion_complete()
            return {
                "success": True,
                "message": f"Moved to position ({x}, {y}, {z})"
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to move: {str(e)}"
            }
    
    def move_above_object(self, object_name: str, 
                         height_offset: float = None) -> Dict:
        """Move above an object at safe height"""
        if height_offset is None:
            height_offset = self.SAFE_HEIGHT
            
        pose_result = self.get_object_pose(object_name)
        if not pose_result["success"]:
            return pose_result
        
        pose = pose_result["pose"]
        target_z = pose[2] + height_offset
        
        return self.move_to_position(pose[0], pose[1], target_z)
    
    def move_to_object(self, object_name: str, z_offset: float = 0.0) -> Dict:
        """Move directly to object position"""
        pose_result = self.get_object_pose(object_name)
        if not pose_result["success"]:
            return pose_result
        
        pose = pose_result["pose"]
        target_z = pose[2] + z_offset
        
        return self.move_to_position(pose[0], pose[1], target_z)
    
    def close_gripper(self) -> Dict:
        """Close gripper to grab object"""
        try:
            self.set_gripper_state('grab')
            return {
                "success": True,
                "message": "Gripper closed"
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to close gripper: {str(e)}"
            }
    
    def open_gripper(self) -> Dict:
        """Open gripper to release object"""
        try:
            self.set_gripper_state('release')
            self.held_object = None
            return {
                "success": True,
                "message": "Gripper opened"
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to open gripper: {str(e)}"
            }
    
    # ==================== COMPOSITE TOOL IMPLEMENTATIONS ====================
    
    def pick_up_object(self, object_name: str) -> Dict:
        """Complete pickup sequence: move above, descend, grab, lift"""
        self.get_logger().info(f'Picking up {object_name}')
        
        # Step 1: Move above object
        result = self.move_above_object(object_name)
        if not result["success"]:
            return result
        
        # Step 2: Descend to object
        result = self.move_to_object(object_name, z_offset=self.PICKUP_OFFSET)
        if not result["success"]:
            return result
        
        # Step 3: Close gripper
        result = self.close_gripper()
        if not result["success"]:
            return result
        
        self.held_object = object_name
        
        # Step 4: Lift up
        pose_result = self.get_object_pose(object_name)
        if pose_result["success"]:
            pose = pose_result["pose"]
            lift_result = self.move_to_position(
                pose[0], pose[1], pose[2] + self.SAFE_HEIGHT
            )
            
        return {
            "success": True,
            "message": f"Successfully picked up {object_name}"
        }
    
    def place_object_on(self, target_object: str, z_offset: float = 5.0) -> Dict:
        """Place held object on target"""
        if self.held_object is None:
            return {
                "success": False,
                "message": "No object currently held"
            }
        
        self.get_logger().info(f'Placing {self.held_object} on {target_object}')
        
        # Step 1: Move above target
        result = self.move_above_object(target_object)
        if not result["success"]:
            return result
        
        # Step 2: Get target pose for precise placement
        pose_result = self.get_object_pose(target_object)
        if not pose_result["success"]:
            return pose_result
        
        target_pose = pose_result["pose"]
        
        # Step 3: Descend to placement height
        # Account for object dimensions (10cm cube + offset)
        placement_height = target_pose[2] + 10 + z_offset
        result = self.move_to_position(
            target_pose[0], target_pose[1], placement_height
        )
        if not result["success"]:
            return result
        
        # Step 4: Release gripper
        result = self.open_gripper()
        if not result["success"]:
            return result
        
        # Step 5: Retract upward
        self.move_to_position(
            target_pose[0], target_pose[1], placement_height + self.SAFE_HEIGHT
        )
        
        return {
            "success": True,
            "message": f"Successfully placed object on {target_object}"
        }
    
    def drop_object_above(self, target_object: str, 
                         drop_height: float = None) -> Dict:
        """Drop held object from above target"""
        if drop_height is None:
            drop_height = self.DROP_HEIGHT
            
        if self.held_object is None:
            return {
                "success": False,
                "message": "No object currently held"
            }
        
        self.get_logger().info(f'Dropping {self.held_object} above {target_object}')
        
        # Get target position
        pose_result = self.get_object_pose(target_object)
        if not pose_result["success"]:
            return pose_result
        
        target_pose = pose_result["pose"]
        
        # Move to drop position
        drop_z = target_pose[2] + drop_height
        result = self.move_to_position(
            target_pose[0], target_pose[1], drop_z
        )
        if not result["success"]:
            return result
        
        # Release
        result = self.open_gripper()
        
        # Move away
        self.move_relative(0, 0, self.SAFE_HEIGHT)
        
        return {
            "success": True,
            "message": f"Dropped object above {target_object}"
        }
    
    def move_relative(self, dx: float, dy: float, dz: float) -> Dict:
        """Move relative to current position"""
        if self.current_pose is None:
            self.update_state()
        
        new_x = self.current_pose[0] + dx
        new_y = self.current_pose[1] + dy
        new_z = self.current_pose[2] + dz
        
        return self.move_to_position(new_x, new_y, new_z)
    
    def press_button(self, button_name: str) -> Dict:
        """Complete button press sequence"""
        self.get_logger().info(f'Pressing {button_name}')
        
        # Move above button
        result = self.move_above_object(button_name, height_offset=10.0)
        if not result["success"]:
            return result
        
        # Get button position
        pose_result = self.get_object_pose(button_name)
        if not pose_result["success"]:
            return pose_result
        
        button_pose = pose_result["pose"]
        
        # Press down (button is 3cm high)
        press_z = button_pose[2] - 2.0  # Press 2cm into button surface
        result = self.move_to_position(
            button_pose[0], button_pose[1], press_z
        )
        if not result["success"]:
            return result
        
        # Hold briefly
        time.sleep(0.5)
        
        # Retract
        self.move_to_position(
            button_pose[0], button_pose[1], button_pose[2] + 10.0
        )
        
        return {
            "success": True,
            "message": f"Button {button_name} pressed"
        }
    
    def stack_objects(self, object_to_stack: str, base_object: str) -> Dict:
        """Stack one object on another"""
        self.get_logger().info(f'Stacking {object_to_stack} on {base_object}')
        
        # Pick up the object to stack
        result = self.pick_up_object(object_to_stack)
        if not result["success"]:
            return result
        
        # Place it on the base object
        result = self.place_object_on(base_object, z_offset=2.0)
        
        return result
    
    def get_held_object(self) -> Dict:
        """Return currently held object"""
        self.update_state()
        return {
            "success": True,
            "held_object": self.held_object,
            "message": f"Currently holding: {self.held_object}" if self.held_object else "Not holding anything"
        }
    
    def wait_for_motion_complete(self) -> Dict:
        """Wait for motion to complete"""
        self.wait_until_motion_complete()
        return {
            "success": True,
            "message": "Motion complete"
        }
    
    def move_to_home(self) -> Dict:
        """Return to home position"""
        self.get_logger().info('Moving to home position')
        return self.move_to_position(*self.HOME_POSITION)
    
    # ==================== TOOL DISPATCHER ====================
    
    def execute_tool(self, tool_name: str, parameters: Dict) -> Dict:
        """Execute a tool by name with given parameters"""
        tool_map = {
            "get_object_pose": self.get_object_pose,
            "move_to_position": self.move_to_position,
            "move_above_object": self.move_above_object,
            "move_to_object": self.move_to_object,
            "pick_up_object": self.pick_up_object,
            "place_object_on": self.place_object_on,
            "drop_object_above": self.drop_object_above,
            "close_gripper": self.close_gripper,
            "open_gripper": self.open_gripper,
            "move_relative": self.move_relative,
            "press_button": self.press_button,
            "stack_objects": self.stack_objects,
            "get_held_object": self.get_held_object,
            "wait_for_motion_complete": self.wait_for_motion_complete,
            "move_to_home": self.move_to_home
        }
        
        if tool_name not in tool_map:
            return {
                "success": False,
                "message": f"Unknown tool: {tool_name}"
            }
        
        try:
            return tool_map[tool_name](**parameters)
        except Exception as e:
            return {
                "success": False,
                "message": f"Error executing {tool_name}: {str(e)}"
            }

def main(args=None):
    rclpy.init(args=args)
    node = UR3ControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
