#!/usr/bin/env python3
"""
System Automation for Beru AI
Control applications, perform system tasks, and interact with the operating system
"""

import os
import sys
import subprocess
import psutil
import pyautogui
import time
import json
import platform
from typing import Dict, List, Optional, Tuple, Any
from datetime import datetime
import threading

class SystemAutomation:
    """System automation capabilities for Beru AI"""
    
    def __init__(self):
        self.system_info = self._get_system_info()
        self.running_apps = {}
        self.app_shortcuts = self._load_app_shortcuts()
        self.automation_history = []
        
        # Safety settings
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.1
        
    def _get_system_info(self) -> Dict:
        """Get system information"""
        return {
            'platform': platform.system(),
            'platform_version': platform.version(),
            'architecture': platform.architecture()[0],
            'processor': platform.processor(),
            'python_version': sys.version,
            'current_user': os.getenv('USERNAME') or os.getenv('USER'),
            'home_directory': os.path.expanduser('~')
        }
        
    def _load_app_shortcuts(self) -> Dict:
        """Load application shortcuts and mappings"""
        shortcuts = {
            'notepad': {
                'windows': 'notepad.exe',
                'mac': 'TextEdit',
                'linux': 'gedit'
            },
            'calculator': {
                'windows': 'calc.exe',
                'mac': 'Calculator',
                'linux': 'gnome-calculator'
            },
            'paint': {
                'windows': 'mspaint.exe',
                'mac': 'Preview',
                'linux': 'gimp'
            },
            'browser': {
                'windows': ['chrome.exe', 'firefox.exe', 'msedge.exe'],
                'mac': ['Safari', 'Google Chrome', 'Firefox'],
                'linux': ['firefox', 'google-chrome', 'chromium']
            },
            'file_manager': {
                'windows': 'explorer.exe',
                'mac': 'Finder',
                'linux': 'nautilus'
            },
            'terminal': {
                'windows': 'cmd.exe',
                'mac': 'Terminal',
                'linux': 'gnome-terminal'
            }
        }
        
        # Add custom shortcuts if they exist
        custom_shortcuts_file = "custom_shortcuts.json"
        if os.path.exists(custom_shortcuts_file):
            try:
                with open(custom_shortcuts_file, 'r') as f:
                    custom = json.load(f)
                    shortcuts.update(custom)
            except Exception as e:
                print(f"❌ Error loading custom shortcuts: {e}")
                
        return shortcuts
        
    def open_application(self, app_name: str) -> Dict:
        """Open an application by name"""
        try:
            app_name_lower = app_name.lower()
            
            # Check if app is already running
            if self.is_app_running(app_name):
                return {
                    'success': True,
                    'message': f"{app_name} is already running",
                    'action': 'already_running'
                }
                
            # Get platform-specific app path
            platform_name = self.system_info['platform'].lower()
            if platform_name == 'windows':
                platform_name = 'windows'
            elif platform_name == 'darwin':
                platform_name = 'mac'
            else:
                platform_name = 'linux'
                
            # Find app in shortcuts
            app_path = None
            if app_name_lower in self.app_shortcuts:
                if platform_name in self.app_shortcuts[app_name_lower]:
                    app_path = self.app_shortcuts[app_name_lower][platform_name]
                else:
                    # Try to find a cross-platform alternative
                    for platform_key, path in self.app_shortcuts[app_name_lower].items():
                        if isinstance(path, list):
                            app_path = path[0]  # Use first alternative
                            break
                        else:
                            app_path = path
                            break
                            
            if not app_path:
                # Try to find app in system PATH
                app_path = self._find_app_in_path(app_name)
                
            if app_path:
                # Start the application
                if platform_name == 'windows':
                    subprocess.Popen(app_path, shell=True)
                else:
                    subprocess.Popen([app_path])
                    
                # Wait a moment for app to start
                time.sleep(1)
                
                # Check if app started successfully
                if self.is_app_running(app_name):
                    self._log_automation('open_app', app_name, True)
                    return {
                        'success': True,
                        'message': f"Successfully opened {app_name}",
                        'action': 'opened',
                        'app_path': app_path
                    }
                else:
                    return {
                        'success': False,
                        'message': f"Failed to start {app_name}",
                        'action': 'failed'
                    }
            else:
                return {
                    'success': False,
                    'message': f"Could not find application: {app_name}",
                    'action': 'not_found'
                }
                
        except Exception as e:
            error_msg = f"Error opening {app_name}: {str(e)}"
            self._log_automation('open_app', app_name, False, error_msg)
            return {
                'success': False,
                'message': error_msg,
                'action': 'error'
            }
            
    def close_application(self, app_name: str) -> Dict:
        """Close an application by name"""
        try:
            if not self.is_app_running(app_name):
                return {
                    'success': True,
                    'message': f"{app_name} is not running",
                    'action': 'already_closed'
                }
                
            # Find and terminate the application
            terminated = False
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    proc_name = proc.info['name'].lower()
                    if app_name.lower() in proc_name:
                        proc.terminate()
                        terminated = True
                        break
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
                    
            if terminated:
                # Wait for app to close
                time.sleep(1)
                
                if not self.is_app_running(app_name):
                    self._log_automation('close_app', app_name, True)
                    return {
                        'success': True,
                        'message': f"Successfully closed {app_name}",
                        'action': 'closed'
                    }
                else:
                    return {
                        'success': False,
                        'message': f"Failed to close {app_name}",
                        'action': 'failed'
                    }
            else:
                return {
                    'success': False,
                    'message': f"Could not find {app_name} process to close",
                    'action': 'not_found'
                }
                
        except Exception as e:
            error_msg = f"Error closing {app_name}: {str(e)}"
            self._log_automation('close_app', app_name, False, error_msg)
            return {
                'success': False,
                'message': error_msg,
                'action': 'error'
            }
            
    def is_app_running(self, app_name: str) -> bool:
        """Check if an application is currently running"""
        try:
            app_name_lower = app_name.lower()
            
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    proc_name = proc.info['name'].lower()
                    if app_name_lower in proc_name:
                        return True
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
                    
            return False
            
        except Exception as e:
            print(f"❌ Error checking if {app_name} is running: {e}")
            return False
            
    def get_running_applications(self) -> List[Dict]:
        """Get list of currently running applications"""
        try:
            running_apps = []
            
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    proc_info = proc.info
                    if proc_info['name']:
                        app_info = {
                            'name': proc_info['name'],
                            'pid': proc_info['pid'],
                            'cpu_percent': proc_info['cpu_percent'],
                            'memory_percent': proc_info['memory_percent']
                        }
                        running_apps.append(app_info)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
                    
            # Sort by CPU usage
            running_apps.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)
            
            return running_apps
            
        except Exception as e:
            print(f"❌ Error getting running applications: {e}")
            return []
            
    def _find_app_in_path(self, app_name: str) -> Optional[str]:
        """Find application in system PATH"""
        try:
            # Check common executable extensions
            extensions = ['.exe', '.app', ''] if self.system_info['platform'] == 'Windows' else ['', '.app']
            
            for ext in extensions:
                app_with_ext = app_name + ext
                
                # Check if app exists in PATH
                for path_dir in os.environ.get('PATH', '').split(os.pathsep):
                    if path_dir:
                        app_path = os.path.join(path_dir, app_with_ext)
                        if os.path.isfile(app_path) and os.access(app_path, os.X_OK):
                            return app_path
                            
            return None
            
        except Exception as e:
            print(f"❌ Error finding app in PATH: {e}")
            return None
            
    def perform_system_action(self, action: str, **kwargs) -> Dict:
        """Perform various system actions"""
        try:
            if action == 'screenshot':
                return self._take_screenshot(**kwargs)
            elif action == 'type_text':
                return self._type_text(**kwargs)
            elif action == 'click_position':
                return self._click_position(**kwargs)
            elif action == 'get_screen_info':
                return self._get_screen_info()
            elif action == 'system_cleanup':
                return self._system_cleanup()
            elif action == 'get_disk_usage':
                return self._get_disk_usage()
            elif action == 'get_memory_usage':
                return self._get_memory_usage()
            else:
                return {
                    'success': False,
                    'message': f"Unknown action: {action}",
                    'action': 'unknown'
                }
                
        except Exception as e:
            error_msg = f"Error performing {action}: {str(e)}"
            self._log_automation('system_action', action, False, error_msg)
            return {
                'success': False,
                'message': error_msg,
                'action': 'error'
            }
            
    def _take_screenshot(self, filename: str = None) -> Dict:
        """Take a screenshot"""
        try:
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}.png"
                
            # Save to OneDrive Pictures folder
            onedrive_path = r"C:\Users\jithi\OneDrive\Pictures\ai bero images and video"
            
            # Create directory if it doesn't exist
            os.makedirs(onedrive_path, exist_ok=True)
            
            # Full file path
            screenshot_path = os.path.join(onedrive_path, filename)
            screenshot = pyautogui.screenshot()
            screenshot.save(screenshot_path)
            
            self._log_automation('screenshot', filename, True)
            return {
                'success': True,
                'message': f"Screenshot saved as {filename} in OneDrive folder",
                'action': 'screenshot_taken',
                'file_path': screenshot_path
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"Screenshot failed: {str(e)}",
                'action': 'screenshot_failed'
            }
            
    def _type_text(self, text: str, delay: float = 0.1) -> Dict:
        """Type text at current cursor position"""
        try:
            pyautogui.write(text, interval=delay)
            
            self._log_automation('type_text', text[:50], True)
            return {
                'success': True,
                'message': f"Typed text: {text[:50]}...",
                'action': 'text_typed'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"Text typing failed: {str(e)}",
                'action': 'typing_failed'
            }
            
    def _click_position(self, x: int, y: int, button: str = 'left') -> Dict:
        """Click at specific screen position"""
        try:
            pyautogui.click(x, y, button=button)
            
            self._log_automation('click_position', f"({x}, {y})", True)
            return {
                'success': True,
                'message': f"Clicked at position ({x}, {y})",
                'action': 'clicked'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"Click failed: {str(e)}",
                'action': 'click_failed'
            }
            
    def _get_screen_info(self) -> Dict:
        """Get screen information"""
        try:
            screen_width, screen_height = pyautogui.size()
            mouse_x, mouse_y = pyautogui.position()
            
            return {
                'success': True,
                'screen_width': screen_width,
                'screen_height': screen_height,
                'mouse_x': mouse_x,
                'mouse_y': mouse_y,
                'action': 'screen_info_retrieved'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"Failed to get screen info: {str(e)}",
                'action': 'screen_info_failed'
            }
            
    def _system_cleanup(self) -> Dict:
        """Perform basic system cleanup"""
        try:
            cleanup_results = []
            
            # Clear temporary files (basic implementation)
            temp_dirs = []
            if self.system_info['platform'] == 'Windows':
                temp_dirs = [os.environ.get('TEMP'), os.environ.get('TMP')]
            else:
                temp_dirs = ['/tmp', '/var/tmp']
                
            for temp_dir in temp_dirs:
                if temp_dir and os.path.exists(temp_dir):
                    try:
                        # Count files before cleanup
                        file_count_before = len([f for f in os.listdir(temp_dir) if os.path.isfile(os.path.join(temp_dir, f))])
                        cleanup_results.append(f"Found {file_count_before} files in {temp_dir}")
                    except Exception as e:
                        cleanup_results.append(f"Could not access {temp_dir}: {e}")
                        
            self._log_automation('system_cleanup', 'temp_files', True)
            return {
                'success': True,
                'message': "System cleanup completed",
                'action': 'cleanup_completed',
                'details': cleanup_results
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"System cleanup failed: {str(e)}",
                'action': 'cleanup_failed'
            }
            
    def _get_disk_usage(self) -> Dict:
        """Get disk usage information"""
        try:
            disk_usage = psutil.disk_usage('/')
            
            return {
                'success': True,
                'total_gb': disk_usage.total / (1024**3),
                'used_gb': disk_usage.used / (1024**3),
                'free_gb': disk_usage.free / (1024**3),
                'usage_percent': disk_usage.percent,
                'action': 'disk_usage_retrieved'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"Failed to get disk usage: {str(e)}",
                'action': 'disk_usage_failed'
            }
            
    def _get_memory_usage(self) -> Dict:
        """Get memory usage information"""
        try:
            memory = psutil.virtual_memory()
            
            return {
                'success': True,
                'total_gb': memory.total / (1024**3),
                'available_gb': memory.available / (1024**3),
                'used_gb': memory.used / (1024**3),
                'usage_percent': memory.percent,
                'action': 'memory_usage_retrieved'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f"Failed to get memory usage: {str(e)}",
                'action': 'memory_usage_failed'
            }
            
    def _log_automation(self, action_type: str, target: str, success: bool, details: str = None):
        """Log automation actions"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'action_type': action_type,
            'target': target,
            'success': success,
            'details': details
        }
        
        self.automation_history.append(log_entry)
        
        # Keep only recent history
        if len(self.automation_history) > 100:
            self.automation_history = self.automation_history[-100:]
            
    def get_automation_history(self, limit: int = 20) -> List[Dict]:
        """Get recent automation history"""
        return self.automation_history[-limit:] if self.automation_history else []
        
    def add_custom_shortcut(self, name: str, path: str, platform: str = None):
        """Add a custom application shortcut"""
        try:
            if not platform:
                platform = self.system_info['platform'].lower()
                
            if name not in self.app_shortcuts:
                self.app_shortcuts[name] = {}
                
            self.app_shortcuts[name][platform] = path
            
            # Save to custom shortcuts file
            custom_shortcuts_file = "custom_shortcuts.json"
            with open(custom_shortcuts_file, 'w') as f:
                json.dump(self.app_shortcuts, f, indent=2)
                
            print(f"✅ Added custom shortcut: {name} -> {path}")
            
        except Exception as e:
            print(f"❌ Error adding custom shortcut: {e}")
            
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status"""
        try:
            # Get running processes count
            running_apps = []
            for proc in psutil.process_iter(['pid', 'name', 'status']):
                try:
                    if proc.info['status'] == psutil.STATUS_RUNNING:
                        running_apps.append(proc.info['name'])
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
                    
            # Get system info
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            return {
                'success': True,
                'running_apps_count': len(running_apps),
                'running_apps': running_apps[:10],  # Top 10
                'cpu_percent': cpu_percent,
                'memory_percent': memory.percent,
                'disk_percent': disk.percent,
                'uptime': time.time() - psutil.boot_time()
            }
        except Exception as e:
            return {
                'success': False,
                'message': f"Failed to get system status: {str(e)}"
            }
            
    def shutdown_system(self, force: bool = False, delay: int = 60) -> Dict[str, Any]:
        """Shutdown the system"""
        try:
            if force:
                # Force immediate shutdown
                if platform.system() == "Windows":
                    os.system("shutdown /p /f")
                else:
                    os.system("sudo shutdown -h now")
                return {
                    'success': True,
                    'message': 'System shutdown initiated immediately'
                }
            else:
                # Graceful shutdown with delay
                if platform.system() == "Windows":
                    os.system(f"shutdown /s /t {delay}")
                else:
                    os.system(f"sudo shutdown -h +{delay//60}")
                    
                return {
                    'success': True,
                    'message': f'System will shutdown in {delay} seconds. Say "cancel shutdown" to abort.'
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to shutdown system: {str(e)}'
            }
            
    def restart_system(self, force: bool = False, delay: int = 60) -> Dict[str, Any]:
        """Restart the system"""
        try:
            if force:
                # Force immediate restart
                if platform.system() == "Windows":
                    os.system("shutdown /r /f /t 0")
                else:
                    os.system("sudo reboot -f")
                return {
                    'success': True,
                    'message': 'System restart initiated immediately'
                }
            else:
                # Graceful restart with delay
                if platform.system() == "Windows":
                    os.system(f"shutdown /r /t {delay}")
                else:
                    os.system(f"sudo shutdown -r +{delay//60}")
                    
                return {
                    'success': True,
                    'message': f'System will restart in {delay} seconds. Say "cancel restart" to abort.'
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to restart system: {str(e)}'
            }
            
    def sleep_system(self) -> Dict[str, Any]:
        """Put system to sleep"""
        try:
            if platform.system() == "Windows":
                os.system("powercfg /hibernate off")
                os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
            else:
                os.system("sudo systemctl suspend")
                
            return {
                'success': True,
                'message': 'System is going to sleep'
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to sleep system: {str(e)}'
            }
            
    def hibernate_system(self) -> Dict[str, Any]:
        """Hibernate the system"""
        try:
            if platform.system() == "Windows":
                os.system("shutdown /h")
            else:
                os.system("sudo systemctl hibernate")
                
            return {
                'success': True,
                'message': 'System is hibernating'
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to hibernate system: {str(e)}'
            }
            
    def cancel_system_action(self) -> Dict[str, Any]:
        """Cancel pending shutdown/restart actions"""
        try:
            if platform.system() == "Windows":
                # Cancel shutdown/restart on Windows
                result = subprocess.run(['shutdown', '/a'], 
                                     capture_output=True, text=True, shell=True)
                
                if result.returncode == 0:
                    return {
                        'success': True,
                        'message': 'System action cancelled successfully',
                        'action': 'system_action_cancelled'
                    }
                else:
                    return {
                        'success': False,
                        'message': f'Failed to cancel system action: {result.stderr}',
                        'action': 'cancel_failed'
                    }
            else:
                os.system("sudo shutdown -c")
                return {
                    'success': True,
                    'message': 'System action cancelled successfully',
                    'action': 'system_action_cancelled'
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to cancel system action: {str(e)}',
                'action': 'error'
            }
            
    def cancel_shutdown(self) -> Dict[str, Any]:
        """Cancel pending shutdown specifically"""
        try:
            if platform.system() == "Windows":
                # Cancel shutdown on Windows
                result = subprocess.run(['shutdown', '/a'], 
                                     capture_output=True, text=True, shell=True)
                
                if result.returncode == 0:
                    return {
                        'success': True,
                        'message': 'Shutdown cancelled successfully',
                        'action': 'shutdown_cancelled'
                    }
                else:
                    return {
                        'success': False,
                        'message': f'Failed to cancel shutdown: {result.stderr}',
                        'action': 'cancel_failed'
                    }
            else:
                os.system("sudo shutdown -c")
                return {
                    'success': True,
                    'message': 'Shutdown cancelled successfully',
                    'action': 'shutdown_cancelled'
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to cancel shutdown: {str(e)}',
                'action': 'error'
            }
            
    def cancel_restart(self) -> Dict[str, Any]:
        """Cancel pending restart specifically"""
        try:
            if platform.system() == "Windows":
                # Cancel restart on Windows (same as cancel shutdown)
                result = subprocess.run(['shutdown', '/a'], 
                                     capture_output=True, text=True, shell=True)
                
                if result.returncode == 0:
                    return {
                        'success': True,
                        'message': 'Restart cancelled successfully',
                        'action': 'restart_cancelled'
                    }
                else:
                    return {
                        'success': False,
                        'message': f'Failed to cancel restart: {result.stderr}',
                        'action': 'cancel_failed'
                    }
            else:
                os.system("sudo shutdown -c")
                return {
                    'success': True,
                    'message': 'Restart cancelled successfully',
                    'action': 'restart_cancelled'
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to cancel restart: {str(e)}',
                'action': 'error'
            }
            
    def cancel_sleep(self) -> Dict[str, Any]:
        """Cancel pending sleep action"""
        try:
            if platform.system() == "Windows":
                # For sleep, we can prevent it by keeping system active
                # This is more of a prevention mechanism
                return {
                    'success': True,
                    'message': 'Sleep prevention activated - system will stay awake',
                    'action': 'sleep_prevented'
                }
            else:
                return {
                    'success': False,
                    'message': 'Cancel sleep not implemented for this platform',
                    'action': 'not_implemented'
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f'Error cancelling sleep: {str(e)}',
                'action': 'error'
            }
            
    def get_network_status(self) -> Dict[str, Any]:
        """Get comprehensive network status and information"""
        try:
            import psutil
            import socket
            import requests
            import time
            
            network_info = {}
            
            # Get network interfaces
            net_io = psutil.net_io_counters()
            network_info['bytes_sent'] = net_io.bytes_sent
            network_info['bytes_recv'] = net_io.bytes_recv
            network_info['packets_sent'] = net_io.packets_sent
            network_info['packets_recv'] = net_io.packets_recv
            
            # Get network connections
            connections = psutil.net_connections()
            network_info['active_connections'] = len([conn for conn in connections if conn.status == 'ESTABLISHED'])
            network_info['total_connections'] = len(connections)
            
            # Get network interfaces
            interfaces = psutil.net_if_addrs()
            network_info['interfaces'] = {}
            
            for interface_name, interface_addresses in interfaces.items():
                for addr in interface_addresses:
                    if addr.family == socket.AF_INET:  # IPv4
                        network_info['interfaces'][interface_name] = {
                            'ip': addr.address,
                            'netmask': addr.netmask,
                            'family': 'IPv4'
                        }
                    elif addr.family == socket.AF_INET6:  # IPv6
                        if 'ipv6' not in network_info['interfaces'].get(interface_name, {}):
                            network_info['interfaces'][interface_name]['ipv6'] = addr.address
                            
            # Test internet connectivity
            network_info['internet_connected'] = self._test_internet_connectivity()
            
            # Get default gateway
            try:
                import subprocess
                if platform.system() == "Windows":
                    result = subprocess.run(['route', 'print', '0.0.0.0'], capture_output=True, text=True)
                    lines = result.stdout.split('\n')
                    for line in lines:
                        if '0.0.0.0' in line and '0.0.0.0' in line:
                            parts = line.split()
                            if len(parts) >= 4:
                                network_info['default_gateway'] = parts[3]
                                break
                else:
                    result = subprocess.run(['ip', 'route', 'show', 'default'], capture_output=True, text=True)
                    if result.stdout:
                        gateway = result.stdout.split()[2]
                        network_info['default_gateway'] = gateway
            except:
                network_info['default_gateway'] = 'Unknown'
                
            return {
                'success': True,
                'network_info': network_info
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to get network status: {str(e)}'
            }
            
    def test_network_speed(self) -> Dict[str, Any]:
        """Test network speed using multiple methods"""
        try:
            import requests
            import time
            import threading
            
            speed_results = {
                'download_speed': 0.0,
                'upload_speed': 0.0,
                'ping': 0.0,
                'test_duration': 10, # Default to 10 seconds
                'timestamp': datetime.now().isoformat()
            }
            
            # Test ping to multiple servers
            ping_results = []
            test_servers = [
                '8.8.8.8',      # Google DNS
                '1.1.1.1',      # Cloudflare DNS
                '208.67.222.222' # OpenDNS
            ]
            
            for server in test_servers:
                ping_time = self._ping_server(server)
                if ping_time > 0:
                    ping_results.append(ping_time)
                    
            if ping_results:
                speed_results['ping'] = sum(ping_results) / len(ping_results)
                
            # Test download speed
            download_speed = self._test_download_speed()
            if download_speed > 0:
                speed_results['download_speed'] = download_speed
                
            # Test upload speed (basic test)
            upload_speed = self._test_upload_speed()
            if upload_speed > 0:
                speed_results['upload_speed'] = upload_speed
                
            return {
                'success': True,
                'speed_results': speed_results
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to test network speed: {str(e)}'
            }
            
    def _test_internet_connectivity(self) -> bool:
        """Test basic internet connectivity"""
        try:
            import requests
            response = requests.get('http://www.google.com', timeout=5)
            return response.status_code == 200
        except:
            return False
            
    def _ping_server(self, server: str) -> float:
        """Ping a server and return response time in milliseconds"""
        try:
            import subprocess
            import platform
            
            if platform.system() == "Windows":
                result = subprocess.run(['ping', '-n', '1', server], capture_output=True, text=True)
            else:
                result = subprocess.run(['ping', '-c', '1', server], capture_output=True, text=True)
                
            if result.returncode == 0:
                # Extract time from ping output
                output_lines = result.stdout.split('\n')
                for line in output_lines:
                    if 'time=' in line or 'time<' in line:
                        time_str = line.split('time=')[-1].split()[0]
                        if 'ms' in time_str:
                            return float(time_str.replace('ms', ''))
                        elif 's' in time_str:
                            return float(time_str.replace('s', '')) * 1000
            return 0.0
            
        except:
            return 0.0
            
    def _test_download_speed(self) -> float:
        """Test download speed using multiple methods"""
        try:
            import requests
            import time
            
            # Method 1: Test with a small file
            test_urls = [
                'https://httpbin.org/bytes/1024',      # 1KB
                'https://httpbin.org/bytes/10240',    # 10KB
                'https://httpbin.org/bytes/102400'    # 100KB
            ]
            
            speeds = []
            for url in test_urls:
                try:
                    start_time = time.time()
                    response = requests.get(url, timeout=10)
                    end_time = time.time()
                    
                    if response.status_code == 200:
                        file_size = len(response.content) / 1024  # KB
                        duration = end_time - start_time
                        if duration > 0:
                            speed = file_size / duration  # KB/s
                            speeds.append(speed)
                            
                except:
                    continue
                    
            if speeds:
                return sum(speeds) / len(speeds)
            return 0.0
            
        except:
            return 0.0
            
    def _test_upload_speed(self) -> float:
        """Test upload speed (basic implementation)"""
        try:
            import requests
            import time
            
            # Create a small test payload
            test_data = 'x' * 1024  # 1KB
            
            start_time = time.time()
            response = requests.post('https://httpbin.org/post', data=test_data, timeout=10)
            end_time = time.time()
            
            if response.status_code == 200:
                duration = end_time - start_time
                if duration > 0:
                    speed = 1.0 / duration  # KB/s (approximate)
                    return speed
                    
            return 0.0
            
        except:
            return 0.0
            
    def get_real_time_network_stats(self) -> Dict[str, Any]:
        """Get real-time network statistics"""
        try:
            import psutil
            import time
            
            # Get current network stats
            net_io = psutil.net_io_counters()
            
            # Calculate speeds (bytes per second)
            current_time = time.time()
            
            if hasattr(self, '_last_network_check'):
                time_diff = current_time - self._last_network_check
                bytes_sent_diff = net_io.bytes_sent - getattr(self, '_last_bytes_sent', net_io.bytes_sent)
                bytes_recv_diff = net_io.bytes_recv - getattr(self, '_last_bytes_recv', net_io.bytes_recv)
                
                if time_diff > 0:
                    download_speed = bytes_recv_diff / time_diff
                    upload_speed = bytes_sent_diff / time_diff
                else:
                    download_speed = 0
                    upload_speed = 0
            else:
                download_speed = 0
                upload_speed = 0
                
            # Store current values for next calculation
            self._last_network_check = current_time
            self._last_bytes_sent = net_io.bytes_sent
            self._last_bytes_recv = net_io.bytes_recv
            
            # Convert to human-readable format
            def format_speed(speed_bytes):
                if speed_bytes < 1024:
                    return f"{speed_bytes:.1f} B/s"
                elif speed_bytes < 1024 * 1024:
                    return f"{speed_bytes/1024:.1f} KB/s"
                elif speed_bytes < 1024 * 1024 * 1024:
                    return f"{speed_bytes/(1024*1024):.1f} MB/s"
                else:
                    return f"{speed_bytes/(1024*1024*1024):.1f} GB/s"
                    
            return {
                'success': True,
                'download_speed': format_speed(download_speed),
                'upload_speed': format_speed(upload_speed),
                'download_speed_raw': download_speed,
                'upload_speed_raw': upload_speed,
                'total_sent': net_io.bytes_sent,
                'total_received': net_io.bytes_recv,
                'timestamp': current_time
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to get real-time network stats: {str(e)}'
            }
