# Special Rules | 专项分流规则

为常见公共规则库覆盖不足的服务维护独立规则，优先支持 Egern 原生 YAML 格式。

## 规则目录

| 服务 | 文件 | 当前条目 | 说明 |
| --- | --- | ---: | --- |
| Bybit | [egern/bybit.yaml](egern/bybit.yaml) | 28 | 主站、独立地区域名、API、部分客服及备用域名 |
| Wise | [egern/wise.yaml](egern/wise.yaml) | 11 | 主站、旧域名、短链接、技术域名及部分独立 CDN |
| iFAST | [egern/ifast.yaml](egern/ifast.yaml) | 26 | Global Bank、集团、FSM、Global Markets、区域服务及验证码 |

初始整理日期：2026-12-08。三份规则包含精确域名和后缀匹配；2026-12-08 根据用户提供的域名清单补充 Bybit、Wise 和 iFAST。其中部分第三方资源仅为补充，尚未验证为 App 必需流量。规则不代表服务商官方白名单，也不保证覆盖全部网络请求。

## Egern 订阅方式

本项目仓库为 `15Soren/special-rules`，默认分支为 `main`。

```text
https://raw.githubusercontent.com/15Soren/special-rules/main/egern/bybit.yaml
https://raw.githubusercontent.com/15Soren/special-rules/main/egern/wise.yaml
https://raw.githubusercontent.com/15Soren/special-rules/main/egern/ifast.yaml
```

在 Egern 中新增 Rule Set（规则集合），填入对应 URL，选择自己的策略组，更新间隔可设为 86400 秒。建议将专项金融服务规则放在广告拦截和通用分流前面。以下配置仅是 `rules` 片段，应合并至现有配置而不是覆盖整份配置。

```yaml
rules:
  - rule_set:
      name: Wise
      match: https://raw.githubusercontent.com/15Soren/special-rules/main/egern/wise.yaml
      policy: DIRECT
      update_interval: 86400
  - rule_set:
      name: Bybit
      match: https://raw.githubusercontent.com/15Soren/special-rules/main/egern/bybit.yaml
      policy: DIRECT
      update_interval: 86400
```

示例采用 DIRECT，实际策略按合法可用的网络环境选择；金融服务应避免不必要的出口切换，不对其启用 MITM，并遵守当地法律及平台服务地区限制。

## 维护约定

- 每个服务一个文件，使用小写文件名，保持订阅路径稳定。
- `domain_suffix_set` 用于服务自身域名及其子域名，`domain_set` 用于具体的第三方资源主机。
- 不把整个公共 CDN、通用云存储、身份认证平台或宽泛关键词纳入专项规则；新增项优先依据官方文档和实际连接日志确认。iFAST 文件包含用户提供的 GeeTest / GeeVisit 共享验证码后缀，可能同时匹配其他服务。
- 仅维护域名集合，不写入进程匹配、模糊关键词或客户端策略组；节点和 DIRECT 等策略由客户端自行设置。
- 提交前检查 YAML、域名格式、重复项及已被后缀规则覆盖的精确域名。
- GitHub Actions 在提交和拉取请求时自动检查规则格式；不会自动抓取或更新上游域名。Egern 会定时下载此仓库的新版本，但规则内容需要维护者更新。
- 请勿向公开仓库提交代理节点、订阅密钥、账户资料或包含私人信息的网络日志。

本地检查（需要 Python 3 和 PyYAML）：

```sh
python -m pip install pyyaml
python scripts/validate_rules.py
```

## 参考资料

- [Egern 官方规则文档](https://egernapp.com/zh-CN/docs/configuration/rules/)
- [MetaCubeX GeoSite 数据](https://github.com/MetaCubeX/meta-rules-dat)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)
- [Bybit API 官方文档](https://bybit-exchange.github.io/docs/v5/guide)
- [Wise 开发者文档](https://docs.wise.com/)

本仓库为社区用途的辅助分流规则，与上述服务商及上游项目无隶属关系。参考资料用于后续核查，不表示所有初始域名都已经逐一获得官方确认。
