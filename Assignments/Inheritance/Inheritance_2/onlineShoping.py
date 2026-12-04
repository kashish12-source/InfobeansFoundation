# # 21. Online Subscription Plans
# # Problem Statement

# # Streaming app has multiple subscription plans.

# # Create:

# # abstract class Subscription

# # Child:

# # BasicPlan
# # StandardPlan
# # PremiumPlan

# # Each has different:

# # price
# # screen limits
# from abc import ABC,abstractmethod
# class Subscription(ABC):
#     @abstractmethod
#     def plan(self):
#         pass 

# class BasicPlan(Subscription):
    