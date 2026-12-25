using UnrealBuildTool;
using System.Collections.Generic;

public class WastelandGameTarget : TargetRules
{
    public WastelandGameTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Game;
        DefaultBuildSettings = BuildSettingsVersion.V5;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_4;
        ExtraModuleNames.Add("WastelandGame");
    }
}
