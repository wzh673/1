#include "DamageableTarget.h"

#include "Components/StaticMeshComponent.h"

ADamageableTarget::ADamageableTarget()
{
    PrimaryActorTick.bCanEverTick = false;
    TargetMesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("TargetMesh"));
    SetRootComponent(TargetMesh);
    TargetMesh->SetCollisionProfileName(TEXT("BlockAll"));
}

void ADamageableTarget::BeginPlay()
{
    Super::BeginPlay();
    CurrentHealth = MaxHealth;
    OnTakeAnyDamage.AddDynamic(this, &ADamageableTarget::HandleAnyDamage);
}

void ADamageableTarget::HandleAnyDamage(AActor* DamagedActor, float Damage,
    const UDamageType* DamageType, AController* InstigatedBy, AActor* DamageCauser)
{
    if (Damage <= 0.0f || IsActorBeingDestroyed())
    {
        return;
    }

    CurrentHealth = FMath::Max(0.0f, CurrentHealth - Damage);
    if (CurrentHealth <= 0.0f)
    {
        Destroy();
    }
}
