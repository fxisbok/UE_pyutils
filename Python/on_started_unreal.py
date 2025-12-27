import unreal


def run_unreal_commands(cmd_str: str) -> None:
    world_context = unreal.EditorLevelLibrary.get_editor_world() 
    unreal.SystemLibrary.execute_console_command(world_context, cmd_str)
    unreal.log(f"Startup Command Executed: {cmd_str}")
