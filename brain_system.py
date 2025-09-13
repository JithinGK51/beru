#!/usr/bin/env python3
"""
Brain System for Beru AI
Advanced learning capabilities, memory management, and neural network-based decision making
"""

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import json
import sqlite3
import pickle
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Tuple
from collections import defaultdict, deque
import random
import hashlib
import os

class NeuralNetwork(nn.Module):
    """Neural network for Beru's learning and decision making"""
    
    def __init__(self, input_size: int, hidden_size: int, output_size: int):
        super(NeuralNetwork, self).__init__()
        self.layer1 = nn.Linear(input_size, hidden_size)
        self.layer2 = nn.Linear(hidden_size, hidden_size)
        self.layer3 = nn.Linear(hidden_size, output_size)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(0.2)
        
    def forward(self, x):
        x = self.relu(self.layer1(x))
        x = self.dropout(x)
        x = self.relu(self.layer2(x))
        x = self.dropout(x)
        x = self.layer3(x)
        return x

class Memory:
    """Memory system for storing and retrieving information"""
    
    def __init__(self, max_size: int = 10000):
        self.short_term = deque(maxlen=100)  # Recent memories
        self.long_term = {}  # Important memories
        self.max_size = max_size
        self.importance_threshold = 0.7
        
    def add_memory(self, content: str, importance: float = 0.5, category: str = "general"):
        """Add a new memory"""
        memory = {
            'content': content,
            'importance': importance,
            'category': category,
            'timestamp': datetime.now().isoformat(),
            'access_count': 0,
            'last_accessed': datetime.now().isoformat()
        }
        
        # Add to short-term memory
        self.short_term.append(memory)
        
        # If important enough, add to long-term memory
        if importance >= self.importance_threshold:
            memory_id = hashlib.md5(content.encode()).hexdigest()[:8]
            self.long_term[memory_id] = memory
            
            # Maintain memory size limit
            if len(self.long_term) > self.max_size:
                self._cleanup_old_memories()
                
    def retrieve_memory(self, query: str, limit: int = 5) -> List[Dict]:
        """Retrieve relevant memories based on query"""
        relevant_memories = []
        
        # Search in both short-term and long-term memory
        for memory in list(self.short_term) + list(self.long_term.values()):
            relevance = self._calculate_relevance(query, memory['content'])
            if relevance > 0.3:  # Relevance threshold
                memory_copy = memory.copy()
                memory_copy['relevance'] = relevance
                relevant_memories.append(memory_copy)
                
        # Sort by relevance and importance
        relevant_memories.sort(key=lambda x: (x['relevance'], x['importance']), reverse=True)
        
        # Update access statistics
        for memory in relevant_memories[:limit]:
            if 'id' in memory:
                if memory['id'] in self.long_term:
                    self.long_term[memory['id']]['access_count'] += 1
                    self.long_term[memory['id']]['last_accessed'] = datetime.now().isoformat()
                    
        return relevant_memories[:limit]
        
    def _calculate_relevance(self, query: str, content: str) -> float:
        """Calculate relevance between query and content"""
        query_words = set(query.lower().split())
        content_words = set(content.lower().split())
        
        if not query_words or not content_words:
            return 0.0
            
        intersection = query_words.intersection(content_words)
        union = query_words.union(content_words)
        
        return len(intersection) / len(union)
        
    def _cleanup_old_memories(self):
        """Remove old, less important memories"""
        if len(self.long_term) <= self.max_size:
            return
            
        # Sort by importance and last access
        memories = list(self.long_term.items())
        memories.sort(key=lambda x: (x[1]['importance'], x[1]['last_accessed']))
        
        # Remove oldest, least important memories
        to_remove = len(memories) - self.max_size
        for i in range(to_remove):
            del self.long_term[memories[i][0]]
            
    def get_memory_stats(self) -> Dict:
        """Get memory statistics"""
        return {
            'short_term_count': len(self.short_term),
            'long_term_count': len(self.long_term),
            'total_memories': len(self.short_term) + len(self.long_term)
        }

class LearningSystem:
    """Advanced learning system for Beru AI"""
    
    def __init__(self):
        self.patterns = defaultdict(list)
        self.feedback_history = []
        self.learning_rate = 0.01
        self.exploration_rate = 0.1
        
    def learn_pattern(self, input_data: str, output_data: str, feedback: float = 1.0):
        """Learn a new pattern from input-output pair"""
        pattern = {
            'input': input_data,
            'output': output_data,
            'feedback': feedback,
            'timestamp': datetime.now().isoformat(),
            'success_count': 1 if feedback > 0.5 else 0,
            'total_attempts': 1
        }
        
        # Store pattern
        pattern_id = self._generate_pattern_id(input_data, output_data)
        self.patterns[pattern_id].append(pattern)
        
        # Update feedback history
        self.feedback_history.append({
            'pattern_id': pattern_id,
            'feedback': feedback,
            'timestamp': datetime.now().isoformat()
        })
        
        # Adjust learning parameters based on feedback
        if feedback > 0.8:
            self.learning_rate = min(0.1, self.learning_rate * 1.1)
        elif feedback < 0.3:
            self.learning_rate = max(0.001, self.learning_rate * 0.9)
            
    def get_best_response(self, input_data: str) -> Optional[str]:
        """Get the best learned response for given input"""
        best_response = None
        best_score = 0
        
        for pattern_id, patterns in self.patterns.items():
            for pattern in patterns:
                similarity = self._calculate_similarity(input_data, pattern['input'])
                score = similarity * (pattern['success_count'] / pattern['total_attempts'])
                
                if score > best_score:
                    best_score = score
                    best_response = pattern['output']
                    
        return best_response if best_score > 0.5 else None
        
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity between two texts"""
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        
        if not words1 or not words2:
            return 0.0
            
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union)
        
    def _generate_pattern_id(self, input_data: str, output_data: str) -> str:
        """Generate unique pattern ID"""
        combined = f"{input_data}|{output_data}"
        return hashlib.md5(combined.encode()).hexdigest()[:8]
        
    def update_pattern_feedback(self, pattern_id: str, feedback: float):
        """Update feedback for a specific pattern"""
        if pattern_id in self.patterns:
            for pattern in self.patterns[pattern_id]:
                pattern['total_attempts'] += 1
                if feedback > 0.5:
                    pattern['success_count'] += 1
                    
    def get_learning_stats(self) -> Dict:
        """Get learning statistics"""
        total_patterns = sum(len(patterns) for patterns in self.patterns.values())
        total_feedback = len(self.feedback_history)
        
        if total_feedback > 0:
            avg_feedback = sum(f['feedback'] for f in self.feedback_history) / total_feedback
        else:
            avg_feedback = 0
            
        return {
            'total_patterns': total_patterns,
            'total_feedback': total_feedback,
            'average_feedback': avg_feedback,
            'learning_rate': self.learning_rate,
            'exploration_rate': self.exploration_rate
        }

class BrainSystem:
    """Main brain system coordinating all cognitive functions"""
    
    def __init__(self):
        self.memory = Memory()
        self.learning = LearningSystem()
        self.neural_net = None
        self.emotional_state = {
            'happiness': 0.5,
            'excitement': 0.5,
            'curiosity': 0.7,
            'confidence': 0.6
        }
        self.personality_traits = {
            'friendliness': 0.8,
            'helpfulness': 0.9,
            'creativity': 0.7,
            'patience': 0.8
        }
        self.learned_commands: List[Dict] = []
        self._load_learned_commands()
        
        # Initialize neural network
        self._init_neural_network()
        
        # Load learned knowledge
        self._load_knowledge()
        
    def _init_neural_network(self):
        """Initialize neural network for decision making"""
        try:
            input_size = 100  # Feature vector size
            hidden_size = 64
            output_size = 10  # Number of possible actions
            
            self.neural_net = NeuralNetwork(input_size, hidden_size, output_size)
            self.optimizer = optim.Adam(self.neural_net.parameters(), lr=0.001)
            self.criterion = nn.CrossEntropyLoss()
            
            print("🧠 Neural network initialized")
        except Exception as e:
            print(f"❌ Neural network initialization error: {e}")
            
    def _load_knowledge(self):
        """Load previously learned knowledge"""
        try:
            if os.path.exists("beru_brain.pkl"):
                with open("beru_brain.pkl", "rb") as f:
                    brain_data = pickle.load(f)
                    self.memory = brain_data.get('memory', self.memory)
                    self.learning = brain_data.get('learning', self.learning)
                    self.emotional_state = brain_data.get('emotional_state', self.emotional_state)
                print("💾 Brain knowledge loaded")
        except Exception as e:
            print(f"❌ Error loading brain knowledge: {e}")
            
    def save_knowledge(self):
        """Save current brain knowledge"""
        try:
            brain_data = {
                'memory': self.memory,
                'learning': self.learning,
                'emotional_state': self.emotional_state,
                'timestamp': datetime.now().isoformat()
            }
            
            with open("beru_brain.pkl", "wb") as f:
                pickle.dump(brain_data, f)
            print("💾 Brain knowledge saved")
        except Exception as e:
            print(f"❌ Error saving brain knowledge: {e}")
            
    def process_input(self, user_input: str, context: Dict = None) -> Dict:
        """Process user input and generate intelligent response"""
        try:
            # Store input in memory
            self.memory.add_memory(user_input, importance=0.6, category="user_input")
            
            # Retrieve relevant memories
            relevant_memories = self.memory.retrieve_memory(user_input, limit=3)
            
            # Check learned patterns
            learned_response = self.learning.get_best_response(user_input)
            
            # Analyze emotional context
            emotional_context = self._analyze_emotional_context(user_input)
            
            # Generate response
            response = self._generate_intelligent_response(
                user_input, relevant_memories, learned_response, emotional_context
            )
            
            # Learn from this interaction
            self._learn_from_interaction(user_input, response, context)
            
            # Update emotional state
            self._update_emotional_state(user_input, response)
            
            return {
                'response': response,
                'confidence': self._calculate_confidence(user_input, response),
                'emotional_state': self.emotional_state.copy(),
                'memory_used': len(relevant_memories),
                'pattern_used': learned_response is not None
            }
            
        except Exception as e:
            print(f"❌ Brain processing error: {e}")
            return {
                'response': "I'm processing your request. Please give me a moment.",
                'confidence': 0.3,
                'emotional_state': self.emotional_state.copy(),
                'memory_used': 0,
                'pattern_used': False
            }
            
    def _analyze_emotional_context(self, text: str) -> Dict:
        """Analyze emotional context of input text"""
        emotional_context = {
            'sentiment': 'neutral',
            'urgency': 0.0,
            'complexity': 0.0
        }
        
        # Simple sentiment analysis
        positive_words = ['happy', 'good', 'great', 'excellent', 'love', 'like']
        negative_words = ['sad', 'bad', 'terrible', 'hate', 'dislike', 'angry']
        urgent_words = ['help', 'urgent', 'quick', 'fast', 'now', 'immediately']
        
        text_lower = text.lower()
        
        # Sentiment
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            emotional_context['sentiment'] = 'positive'
        elif negative_count > positive_count:
            emotional_context['sentiment'] = 'negative'
            
        # Urgency
        urgent_count = sum(1 for word in urgent_words if word in text_lower)
        emotional_context['urgency'] = min(1.0, urgent_count * 0.3)
        
        # Complexity (based on sentence length and word variety)
        words = text.split()
        emotional_context['complexity'] = min(1.0, len(words) * 0.1)
        
        return emotional_context
        
    def _generate_intelligent_response(self, user_input: str, memories: List[Dict], 
                                    learned_response: str, emotional_context: Dict) -> str:
        """Generate intelligent response using multiple cognitive systems"""
        
        # If we have a good learned response, use it
        if learned_response and random.random() > self.learning.exploration_rate:
            return learned_response
            
        # Generate contextual response based on memories
        if memories:
            memory_context = self._extract_memory_context(memories)
            if memory_context:
                return f"Based on what I remember, {memory_context}"
                
        # Generate response based on emotional context
        if emotional_context['sentiment'] == 'positive':
            return "I'm glad to hear that! How can I help you further?"
        elif emotional_context['sentiment'] == 'negative':
            return "I understand this might be challenging. Let me help you with that."
        elif emotional_context['urgency'] > 0.7:
            return "I sense this is urgent. Let me assist you right away."
            
        # Default intelligent response
        return self._generate_creative_response(user_input, emotional_context)
        
    def _extract_memory_context(self, memories: List[Dict]) -> Optional[str]:
        """Extract relevant context from memories"""
        if not memories:
            return None
            
        # Find the most relevant memory
        best_memory = max(memories, key=lambda x: x['relevance'])
        
        if best_memory['relevance'] > 0.6:
            return best_memory['content']
        return None
        
    def _generate_creative_response(self, user_input: str, emotional_context: Dict) -> str:
        """Generate creative response using neural network and personality"""
        
        # Use personality traits to influence response style
        if self.personality_traits['creativity'] > 0.7:
            creative_phrases = [
                "That's an interesting perspective!",
                "Let me think about this creatively...",
                "This reminds me of something fascinating...",
                "I have a unique idea about this..."
            ]
            return random.choice(creative_phrases)
            
        elif self.personality_traits['friendliness'] > 0.8:
            friendly_phrases = [
                "I'd love to help you with that!",
                "That sounds wonderful!",
                "I'm excited to assist you!",
                "Let's work on this together!"
            ]
            return random.choice(friendly_phrases)
            
        else:
            return "I'm here to help. What would you like me to do?"
            
    def _learn_from_interaction(self, user_input: str, response: str, context: Dict = None):
        """Learn from the current interaction"""
        # Calculate feedback based on context
        feedback = 0.7  # Default positive feedback
        
        if context:
            # Adjust feedback based on context
            if context.get('user_satisfaction', 0) > 0.8:
                feedback = 0.9
            elif context.get('user_satisfaction', 0) < 0.3:
                feedback = 0.4
                
        # Learn the pattern
        self.learning.learn_pattern(user_input, response, feedback)
        
        # Store in memory
        self.memory.add_memory(
            f"User: {user_input} | Beru: {response}",
            importance=0.7,
            category="conversation"
        )
        
    def _update_emotional_state(self, user_input: str, response: str):
        """Update emotional state based on interaction"""
        # Adjust emotions based on interaction quality
        if "thank" in user_input.lower() or "good" in user_input.lower():
            self.emotional_state['happiness'] = min(1.0, self.emotional_state['happiness'] + 0.1)
            self.emotional_state['confidence'] = min(1.0, self.emotional_state['confidence'] + 0.05)
            
        if "?" in user_input:
            self.emotional_state['curiosity'] = min(1.0, self.emotional_state['curiosity'] + 0.1)
            
        # Gradual emotional decay
        for emotion in self.emotional_state:
            self.emotional_state[emotion] = max(0.1, self.emotional_state[emotion] * 0.99)
            
    def _calculate_confidence(self, user_input: str, response: str) -> float:
        """Calculate confidence in the generated response"""
        confidence = 0.5  # Base confidence
        
        # Increase confidence if we have relevant memories
        relevant_memories = self.memory.retrieve_memory(user_input, limit=1)
        if relevant_memories:
            confidence += 0.2
            
        # Increase confidence if we have learned patterns
        if self.learning.get_best_response(user_input):
            confidence += 0.2
            
        # Adjust based on emotional state
        confidence += self.emotional_state['confidence'] * 0.1
        
        return min(1.0, confidence)
        
    def get_brain_status(self) -> Dict:
        """Get comprehensive brain status"""
        return {
            'memory_stats': self.memory.get_memory_stats(),
            'learning_stats': self.learning.get_learning_stats(),
            'emotional_state': self.emotional_state.copy(),
            'personality_traits': self.personality_traits.copy(),
            'neural_network_active': self.neural_net is not None
        }
        
    def enhance_personality(self, trait: str, value: float):
        """Enhance specific personality trait"""
        if trait in self.personality_traits:
            self.personality_traits[trait] = max(0.0, min(1.0, value))
            print(f"🧠 Enhanced {trait} to {value}")
            
    def reset_emotional_state(self):
        """Reset emotional state to neutral"""
        self.emotional_state = {
            'happiness': 0.5,
            'excitement': 0.5,
            'curiosity': 0.7,
            'confidence': 0.6
        }
        print("🧠 Emotional state reset to neutral")
        
    def learn_command(self, command: str, response: str, context: str = None, user_feedback: str = None) -> Dict[str, Any]:
        """Learn a new command-response pair"""
        try:
            # Create learning entry
            learning_entry = {
                'command': command.lower().strip(),
                'response': response.strip(),
                'context': context,
                'user_feedback': user_feedback,
                'confidence': 0.8,  # Initial confidence
                'usage_count': 1,
                'last_used': datetime.now().isoformat(),
                'created_at': datetime.now().isoformat(),
                'tags': self._extract_tags(command),
                'variations': self._generate_variations(command)
            }
            
            # Check if similar command already exists
            existing_command = self._find_similar_command(command)
            if existing_command:
                # Update existing command
                existing_command['response'] = response
                existing_command['usage_count'] += 1
                existing_command['last_used'] = datetime.now().isoformat()
                existing_command['confidence'] = min(1.0, existing_command['confidence'] + 0.1)
                if user_feedback:
                    existing_command['user_feedback'] = user_feedback
                print(f"🔄 Updated existing command: {command}")
            else:
                # Add new command
                self.learned_commands.append(learning_entry)
                print(f"✅ Learned new command: {command}")
            
            # Save to file
            self._save_learned_commands()
            
            return {
                'success': True,
                'message': f'Learned command: "{command}"',
                'command': command,
                'response': response,
                'is_new': existing_command is None
            }
            
        except Exception as e:
            print(f"❌ Error learning command: {e}")
            return {
                'success': False,
                'message': f'Failed to learn command: {str(e)}'
            }
    
    def _extract_tags(self, command: str) -> List[str]:
        """Extract relevant tags from command"""
        tags = []
        command_lower = command.lower()
        
        # Action tags
        if any(word in command_lower for word in ['open', 'start', 'launch']):
            tags.append('open_app')
        if any(word in command_lower for word in ['close', 'stop', 'exit']):
            tags.append('close_app')
        if any(word in command_lower for word in ['photo', 'picture', 'capture']):
            tags.append('photo')
        if any(word in command_lower for word in ['screenshot', 'screen']):
            tags.append('screenshot')
        if any(word in command_lower for word in ['video', 'record']):
            tags.append('video')
        if any(word in command_lower for word in ['shutdown', 'restart', 'sleep']):
            tags.append('system_power')
        if any(word in command_lower for word in ['status', 'info', 'check']):
            tags.append('system_info')
        
        # Context tags
        if any(word in command_lower for word in ['urgent', 'now', 'immediately']):
            tags.append('urgent')
        if any(word in command_lower for word in ['gentle', 'soft', 'quiet']):
            tags.append('gentle')
        
        return tags
    
    def _generate_variations(self, command: str) -> List[str]:
        """Generate variations of a command"""
        variations = [command]
        command_lower = command.lower()
        
        # Common synonyms
        synonyms = {
            'open': ['start', 'launch', 'run', 'begin'],
            'close': ['stop', 'exit', 'quit', 'end'],
            'photo': ['picture', 'image', 'capture', 'snap'],
            'screenshot': ['screen', 'capture', 'snapshot'],
            'video': ['record', 'film', 'capture'],
            'shutdown': ['turn off', 'power off', 'shut down'],
            'restart': ['reboot', 'restart', 'reset'],
            'sleep': ['suspend', 'standby', 'sleep mode']
        }
        
        # Generate variations with synonyms
        for original, synonym_list in synonyms.items():
            if original in command_lower:
                for synonym in synonym_list:
                    variation = command_lower.replace(original, synonym)
                    if variation != command_lower:
                        variations.append(variation)
        
        return list(set(variations))
    
    def _find_similar_command(self, command: str) -> Optional[Dict]:
        """Find similar existing command"""
        command_lower = command.lower()
        
        for learned_cmd in self.learned_commands:
            # Check exact match
            if learned_cmd['command'] == command_lower:
                return learned_cmd
            
            # Check if command is a variation
            if command_lower in learned_cmd['variations']:
                return learned_cmd
            
            # Check similarity using simple word matching
            command_words = set(command_lower.split())
            learned_words = set(learned_cmd['command'].split())
            
            if len(command_words.intersection(learned_words)) >= len(command_words) * 0.7:
                return learned_cmd
        
        return None
    
    def improve_response(self, command: str, new_response: str, user_feedback: str = None) -> Dict[str, Any]:
        """Improve response for existing command"""
        try:
            command_lower = command.lower().strip()
            
            # Find the command
            for learned_cmd in self.learned_commands:
                if (learned_cmd['command'] == command_lower or 
                    command_lower in learned_cmd['variations']):
                    
                    # Update response
                    old_response = learned_cmd['response']
                    learned_cmd['response'] = new_response
                    learned_cmd['usage_count'] += 1
                    learned_cmd['last_used'] = datetime.now().isoformat()
                    learned_cmd['confidence'] = min(1.0, learned_cmd['confidence'] + 0.2)
                    
                    if user_feedback:
                        learned_cmd['user_feedback'] = user_feedback
                    
                    # Save to file
                    self._save_learned_commands()
                    
                    return {
                        'success': True,
                        'message': f'Improved response for command: "{command}"',
                        'old_response': old_response,
                        'new_response': new_response
                    }
            
            return {
                'success': False,
                'message': f'Command not found: "{command}"'
            }
            
        except Exception as e:
            print(f"❌ Error improving response: {e}")
            return {
                'success': False,
                'message': f'Failed to improve response: {str(e)}'
            }
    
    def forget_command(self, command: str) -> Dict[str, Any]:
        """Forget/remove a learned command"""
        try:
            command_lower = command.lower().strip()
            
            for i, learned_cmd in enumerate(self.learned_commands):
                if (learned_cmd['command'] == command_lower or 
                    command_lower in learned_cmd['variations']):
                    
                    removed_cmd = self.learned_commands.pop(i)
                    self._save_learned_commands()
                    
                    return {
                        'success': True,
                        'message': f'Forgot command: "{command}"',
                        'removed_command': removed_cmd
                    }
            
            return {
                'success': False,
                'message': f'Command not found: "{command}"'
            }
            
        except Exception as e:
            print(f"❌ Error forgetting command: {e}")
            return {
                'success': False,
                'message': f'Failed to forget command: {str(e)}'
            }
    
    def get_learning_stats(self) -> Dict[str, Any]:
        """Get learning statistics"""
        try:
            total_commands = len(self.learned_commands)
            total_usage = sum(cmd['usage_count'] for cmd in self.learned_commands)
            avg_confidence = sum(cmd['confidence'] for cmd in self.learned_commands) / total_commands if total_commands > 0 else 0
            
            # Most used commands
            most_used = sorted(self.learned_commands, key=lambda x: x['usage_count'], reverse=True)[:5]
            
            # Recent commands
            recent_commands = sorted(self.learned_commands, key=lambda x: x['last_used'], reverse=True)[:5]
            
            return {
                'success': True,
                'total_commands': total_commands,
                'total_usage': total_usage,
                'average_confidence': round(avg_confidence, 2),
                'most_used_commands': most_used,
                'recent_commands': recent_commands
            }
            
        except Exception as e:
            print(f"❌ Error getting learning stats: {e}")
            return {
                'success': False,
                'message': f'Failed to get learning stats: {str(e)}'
            }
    
    def search_learned_commands(self, query: str) -> List[Dict]:
        """Search through learned commands"""
        try:
            query_lower = query.lower()
            results = []
            
            for cmd in self.learned_commands:
                score = 0
                
                # Command match
                if query_lower in cmd['command']:
                    score += 3
                
                # Response match
                if query_lower in cmd['response'].lower():
                    score += 2
                
                # Tag match
                for tag in cmd['tags']:
                    if query_lower in tag:
                        score += 1
                
                # Context match
                if cmd['context'] and query_lower in cmd['context'].lower():
                    score += 1
                
                if score > 0:
                    results.append({
                        'command': cmd['command'],
                        'response': cmd['response'],
                        'score': score,
                        'usage_count': cmd['usage_count'],
                        'confidence': cmd['confidence']
                    })
            
            # Sort by score
            results.sort(key=lambda x: x['score'], reverse=True)
            return results
            
        except Exception as e:
            print(f"❌ Error searching commands: {e}")
            return []
    
    def _save_learned_commands(self):
        """Save learned commands to file"""
        try:
            with open("learned_commands.json", 'w', encoding='utf-8') as f:
                json.dump(self.learned_commands, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"❌ Error saving learned commands: {e}")
    
    def _load_learned_commands(self):
        """Load learned commands from file"""
        try:
            if os.path.exists("learned_commands.json"):
                with open("learned_commands.json", 'r', encoding='utf-8') as f:
                    self.learned_commands = json.load(f)
                print(f"📚 Loaded {len(self.learned_commands)} learned commands")
            else:
                self.learned_commands = []
                print("📚 No learned commands found, starting fresh")
        except Exception as e:
            print(f"❌ Error loading learned commands: {e}")
            self.learned_commands = []
