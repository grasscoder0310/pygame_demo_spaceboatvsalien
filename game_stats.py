
class GameStats():
    """跟踪游戏的统计信息"""
    def __init__(self, aisettings):
        self.ai_settings = aisettings
        self.reset_stats()

    def reset_stats(self):
        """初始化再游戏运行期间可能变化的统计信息"""
        self.ship_left = self.ai_settings.ship_limit

