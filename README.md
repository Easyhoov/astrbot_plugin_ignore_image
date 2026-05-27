# astrbot_plugin_ignore_image

群聊中纯图片消息不触发 LLM，带文字的消息正常处理。适用于使用只有text类型的大模型。

## 功能

| 消息类型 | 行为 |
|---------|------|
| 纯图片 | ✅ 完全忽略，不触发任何响应 |
| 纯文字 | ✅ 正常处理 |
| 图片+文字 | ✅ 正常处理（忽略图片部分，文字照常） |
| 私聊 | ✅ 不受影响（只过滤群聊） |

## 安装

将插件目录放入 AstrBot 的 `data/plugins/` 下：

```
data/plugins/astrbot_plugin_ignore_image/
├── main.py
├── metadata.yaml
└── README.md
```

重启 AstrBot 或在 WebUI 插件页面重载即可。

## 工作原理

通过 `@filter.on_waiting_llm_request()` 事件钩子，在消息进入 LLM 之前拦截：

1. 检查是否为群聊消息（私聊不过滤）
2. 遍历消息链，判断是否存在 `Plain` 文字组件
3. 如果没有文字内容 → 调用 `event.stop_event()` 停止事件传播

## 无外部依赖

纯 AstrBot API 实现，不需要额外安装任何 Python 包。

## License

MIT
