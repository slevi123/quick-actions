from quick_actions.config.types.ActionConfig import ActionConfig


class Formatter:
    def __init__(self, adapter_config) -> None:
        self.adapter_config = adapter_config

    def format_action(self, action: ActionConfig) -> str:
        return (
            f"{self.style_label(action.label)} " f"{self.style_id(action.id)} ".strip()
        )
        # TODO: re add prefix and tags
        return (
            f"{self.style_label(action.label)} "
            f"{self.style_id(action.id)} {self.style_prefix(action.prefix)} {self.style_tags(action.tags)} ".strip()
        )

    def style_label(self, label):
        label_template = self.adapter_config.format.label_style
        return label_template.replace("{label}", label)

    def style_id(self, id):
        if not self.adapter_config.format.show_ids:
            return ""
        id_template = self.adapter_config.format.id_style
        return id_template.replace("{id}", id)

    def style_tags(self, tags):
        if not self.adapter_config.format.show_tags:
            return ""

        tag_template = self.adapter_config.format.tag_style
        tag_separator = self.adapter_config.format.tag_separator

        tags_decorated = [tag_template.replace("{tag}", tag) for tag in tags]
        return tag_separator.join(tags_decorated)

    def style_prefix(self, prefix):
        if not self.adapter_config.format.show_prefixes or prefix is None:
            return ""

        prefix_template = self.adapter_config.format.prefix_style

        return prefix_template.replace("{prefix}", prefix)
