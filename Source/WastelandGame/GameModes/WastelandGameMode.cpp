#include "WastelandGameMode.h"
#include "Characters/WastelandCharacter.h"

AWastelandGameMode::AWastelandGameMode()
{
    DefaultPawnClass = AWastelandCharacter::StaticClass();
}
