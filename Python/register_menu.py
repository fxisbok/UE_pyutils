import unreal

class CONST:
    TMP_DATA = {
        "menu_name1": {
            "submenu_name1": {
                "tooltip": "basic tooltip",
                "cmd": "unreal.log('hello world!')"
            },
            "submenu_name2": {
                "tooltip": "basic tooltip",
                "cmd": "unreal.log('hello world!')"
            },
        },
        "menu_name2": {
            "submenu_name3": {
                "tooltip": "basic tooltip",
                "cmd": "unreal.log('hello world!')"
            },
            "submenu_name4": {
                "tooltip": "basic tooltip",
                "cmd": "unreal.log('hello world!')"
            },
        },
    }

    LOG_PREFIX = ":: CUSTOM SCRIPTS (fxisbok) :: "

class ASSET_CONTEXT:
    def register_asset_context_menu_batch(self, menu_data: dict=CONST.TMP_DATA):
        """
        register for multiple menu - submenu actions
        :param menu_data: dict for menu data. default value is tmp data for debug
        :return: None
        """
        if menu_data == {}:
            unreal.log(f"{CONST.LOG_PREFIX}USE TMP DATA MENU")
            menu_data = CONST.TMP_DATA

        menu_name = "ContentBrowser.AssetContextMenu"
        menu = unreal.ToolMenus.get().find_menu(menu_name)
        print(help(menu.add_section))
        menu.add_section(
            "PythonModuleTools",
            "Custom Scripts (fxisbok)",
            unreal.Name(""),
            unreal.ToolMenuInsertType.DEFAULT
        )

        for m_name, sm_dict in menu_data.items():
            self.register_asset_context_menu(m_name, sm_dict)

    def register_asset_context_menu(self, menu_label: str, submenu_data: dict) -> None:
        """
        register asset context menu. for multiple register
        :param menu_label: label for main menu
        :param submenu_data: data for submenu items
        :return: None
        """
        menu_name = "ContentBrowser.AssetContextMenu"
        menu = unreal.ToolMenus.get().find_menu(menu_name)
        if not menu:
            unreal.log_error(f"{CONST.LOG_PREFIX}COULD NOT FIND MENU. '{menu_name}'")
            return

        section_name = "PythonModuleTools"
        submenu_entry_name = f"{menu_label.replace(' ', '_')}_SubMenu"

        sub_menu = menu.add_sub_menu(
            owner="AssetContextMenu",
            section_name=section_name,
            name=unreal.Name(submenu_entry_name),
            label=menu_label,
            tool_tip=""
        )

        for sub_name, sub_data in submenu_data.items():
            entry = unreal.ToolMenuEntry(
                name=sub_name,
                type = unreal.MultiBlockType.MENU_ENTRY
            )
            entry.set_label(sub_name)
            entry.set_string_command(
                unreal.ToolMenuStringCommandType.PYTHON,
                "",
                sub_data["cmd"]
            )
            sub_menu.add_menu_entry(sub_name, entry)
            unreal.log(f"{CONST.LOG_PREFIX}ADDED ASSETCONTEXTMENU '{menu_label}/{sub_name}'")

class DEFAULT_CONTEXT:
    def register_context_menu_batch(self, menu_data: dict=CONST.TMP_DATA, owner_name: str="AddNewContextMenu", section_name: str="PythonModuleTools"):
        """
        register for multiple menu - submenu actions
        :param menu_data: dict for menu data. default value is tmp data for debug
        :return: None
        """
        if menu_data == {}:
            unreal.log(f"{CONST.LOG_PREFIX}USE TMP DATA MENU")
            menu_data = CONST.TMP_DATA

        menu_name = "ContentBrowser.AddNewContextMenu"
        menu = unreal.ToolMenus.get().find_menu(menu_name)
        print(help(menu.add_section))
        menu.add_section(
            # "PythonModuleTools",
            section_name,
            "Custom Scripts (fxisbok)",
            unreal.Name(""),
            unreal.ToolMenuInsertType.DEFAULT
        )

        for m_name, sm_dict in menu_data.items():
            self.register_context_menu(m_name, sm_dict, owner_name, section_name)

    def register_context_menu(self, menu_label: str, submenu_data: dict, owner_name: str, section_name: str) -> None:
        """
        register asset context menu. for multiple register
        :param menu_label: label for main menu
        :param submenu_data: data for submenu items
        :return: None
        """
        menu_name = "ContentBrowser.AddNewContextMenu"
        menu = unreal.ToolMenus.get().find_menu(menu_name)
        if not menu:
            unreal.log_error(f"{CONST.LOG_PREFIX}COULD NOT FIND MENU. '{menu_name}'")
            return

        # section_name = "PythonModuleTools"
        submenu_entry_name = f"{menu_label.replace(' ', '_')}_SubMenu"

        sub_menu = menu.add_sub_menu(
            # owner="AddNewContextMenu",
            owner=owner_name,
            section_name=section_name,
            name=unreal.Name(submenu_entry_name),
            label=menu_label,
            tool_tip=""
        )

        for sub_name, sub_data in submenu_data.items():
            entry = unreal.ToolMenuEntry(
                name=sub_name,
                type = unreal.MultiBlockType.MENU_ENTRY
            )
            entry.set_label(sub_name)
            entry.set_string_command(
                unreal.ToolMenuStringCommandType.PYTHON,
                "",
                sub_data["cmd"]
            )
            sub_menu.add_menu_entry(sub_name, entry)
            unreal.log(f"{CONST.LOG_PREFIX}ADDED CONTEXTMENU '{menu_label}/{sub_name}'")

