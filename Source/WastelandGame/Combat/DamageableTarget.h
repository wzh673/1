#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "DamageableTarget.generated.h"

class UStaticMeshComponent;

UCLASS()
class WASTELANDGAME_API ADamageableTarget : public AActor
{
    GENERATED_BODY()

public:
    ADamageableTarget();

protected:
    virtual void BeginPlay() override;

    UFUNCTION()
    void HandleAnyDamage(AActor* DamagedActor, float Damage, const UDamageType* DamageType,
        AController* InstigatedBy, AActor* DamageCauser);

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Target")
    TObjectPtr<UStaticMeshComponent> TargetMesh;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category="Target")
    float MaxHealth = 100.0f;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Target")
    float CurrentHealth = 100.0f;
};
