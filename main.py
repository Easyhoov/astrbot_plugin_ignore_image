from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.star import Context, Star, register
import astrbot.api.message_components as Comp


@register(
    "astrbot_plugin_ignore_image",
    "Easyhoov",
    "群聊中纯图片消息不触发LLM",
    "1.0.0",
)
class IgnoreImagePlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)

    @filter.on_waiting_llm_request()
    async def ignore_image_messages(self, event: AstrMessageEvent):
        """在LLM处理前检查，纯图片消息直接跳过"""
        # 只处理群聊
        if not event.get_group_id():
            return

        # 检查消息链
        msg = event.message_obj.message
        if not msg:
            return

        # 判断是否有文字内容
        has_text = any(
            isinstance(seg, Comp.Plain) and seg.text.strip()
            for seg in msg
        )

        # 没有文字 → 停止事件传播，LLM不会被触发
        if not has_text:
            event.stop_event()
