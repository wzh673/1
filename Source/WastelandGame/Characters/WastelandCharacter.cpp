#include "WastelandCharacter.h"

#include "Camera/CameraComponent.h"
#include "Components/CapsuleComponent.h"
#include "DrawDebugHelpers.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/SpringArmComponent.h"
#include "Kismet/GameplayStatics.h"
#include "TimerManager.h"

AWastelandCharacter::AWastelandCharacter()
{
    PrimaryActorTick.bCanEverTick = false;

    GetCapsuleComponent()->InitCapsuleSize(42.0f, 96.0f);

    bUseControllerRotationPitch = false;
    bUseControllerRotationYaw = false;
    bUseControllerRotationRoll = false;

    UCharacterMovementComponent* Movement = GetCharacterMovement();
    Movement->bOrientRotationToMovement = true;
    Movement->RotationRate = FRotator(0.0f, 540.0f, 0.0f);
    Movement->JumpZVelocity = 500.0f;
    Movement->AirControl = 0.35f;
    Movement->MaxWalkSpeed = WalkSpeed;

    CameraBoom = CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom"));
    CameraBoom->SetupAttachment(RootComponent);
    CameraBoom->TargetArmLength = DefaultCameraArmLength;
    CameraBoom->SocketOffset = FVector(0.0f, 65.0f, 70.0f);
    CameraBoom->bUsePawnControlRotation = true;

    FollowCamera = CreateDefaultSubobject<UCameraComponent>(TEXT("FollowCamera"));
    FollowCamera->SetupAttachment(CameraBoom, USpringArmComponent::SocketName);
    FollowCamera->bUsePawnControlRotation = false;
}

void AWastelandCharacter::BeginPlay()
{
    Super::BeginPlay();
    MagazineAmmo = FMath::Clamp(MagazineAmmo, 0, MagazineCapacity);
    ReserveAmmo = FMath::Max(0, ReserveAmmo);
}

void AWastelandCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
    Super::SetupPlayerInputComponent(PlayerInputComponent);

    PlayerInputComponent->BindAxis(TEXT("MoveForward"), this, &AWastelandCharacter::MoveForward);
    PlayerInputComponent->BindAxis(TEXT("MoveRight"), this, &AWastelandCharacter::MoveRight);
    PlayerInputComponent->BindAxis(TEXT("Turn"), this, &AWastelandCharacter::Turn);
    PlayerInputComponent->BindAxis(TEXT("LookUp"), this, &AWastelandCharacter::LookUp);

    PlayerInputComponent->BindAction(TEXT("Jump"), IE_Pressed, this, &ACharacter::Jump);
    PlayerInputComponent->BindAction(TEXT("Jump"), IE_Released, this, &ACharacter::StopJumping);
    PlayerInputComponent->BindAction(TEXT("Sprint"), IE_Pressed, this, &AWastelandCharacter::StartSprint);
    PlayerInputComponent->BindAction(TEXT("Sprint"), IE_Released, this, &AWastelandCharacter::StopSprint);
    PlayerInputComponent->BindAction(TEXT("Fire"), IE_Pressed, this, &AWastelandCharacter::Fire);
    PlayerInputComponent->BindAction(TEXT("Reload"), IE_Pressed, this, &AWastelandCharacter::ReloadWeapon);
    PlayerInputComponent->BindAction(TEXT("Aim"), IE_Pressed, this, &AWastelandCharacter::StartAim);
    PlayerInputComponent->BindAction(TEXT("Aim"), IE_Released, this, &AWastelandCharacter::StopAim);
}

void AWastelandCharacter::MoveForward(float Value)
{
    if (Controller && !FMath::IsNearlyZero(Value))
    {
        const FRotator YawRotation(0.0f, Controller->GetControlRotation().Yaw, 0.0f);
        AddMovementInput(FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X), Value);
    }
}

void AWastelandCharacter::MoveRight(float Value)
{
    if (Controller && !FMath::IsNearlyZero(Value))
    {
        const FRotator YawRotation(0.0f, Controller->GetControlRotation().Yaw, 0.0f);
        AddMovementInput(FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y), Value);
    }
}

void AWastelandCharacter::Turn(float Value)
{
    AddControllerYawInput(Value);
}

void AWastelandCharacter::LookUp(float Value)
{
    AddControllerPitchInput(Value);
}

void AWastelandCharacter::StartSprint()
{
    bWantsToSprint = true;
    if (!bIsAiming && !bIsReloading)
    {
        GetCharacterMovement()->MaxWalkSpeed = SprintSpeed;
    }
}

void AWastelandCharacter::StopSprint()
{
    bWantsToSprint = false;
    GetCharacterMovement()->MaxWalkSpeed = bIsAiming ? AimWalkSpeed : WalkSpeed;
}

void AWastelandCharacter::StartAim()
{
    if (bIsReloading)
    {
        return;
    }

    bIsAiming = true;
    bWantsToSprint = false;
    GetCharacterMovement()->MaxWalkSpeed = AimWalkSpeed;
    CameraBoom->TargetArmLength = AimCameraArmLength;
}

void AWastelandCharacter::StopAim()
{
    bIsAiming = false;
    GetCharacterMovement()->MaxWalkSpeed = bWantsToSprint ? SprintSpeed : WalkSpeed;
    CameraBoom->TargetArmLength = DefaultCameraArmLength;
}

void AWastelandCharacter::ReloadWeapon()
{
    if (bIsReloading || MagazineAmmo >= MagazineCapacity || ReserveAmmo <= 0 || !GetWorld())
    {
        return;
    }

    bIsReloading = true;
    GetCharacterMovement()->MaxWalkSpeed = WalkSpeed;
    GetWorldTimerManager().SetTimer(
        ReloadTimerHandle, this, &AWastelandCharacter::FinishReload,
        ReloadDuration, false);
}

void AWastelandCharacter::FinishReload()
{
    const int32 NeededAmmo = MagazineCapacity - MagazineAmmo;
    const int32 AmmoToLoad = FMath::Min(NeededAmmo, ReserveAmmo);
    MagazineAmmo += AmmoToLoad;
    ReserveAmmo -= AmmoToLoad;
    bIsReloading = false;

    if (bIsAiming)
    {
        GetCharacterMovement()->MaxWalkSpeed = AimWalkSpeed;
    }
    else if (bWantsToSprint)
    {
        GetCharacterMovement()->MaxWalkSpeed = SprintSpeed;
    }
    else
    {
        GetCharacterMovement()->MaxWalkSpeed = WalkSpeed;
    }
}

void AWastelandCharacter::Fire()
{
    if (!Controller || !GetWorld() || bIsReloading || MagazineAmmo <= 0)
    {
        return;
    }

    const float Now = GetWorld()->GetTimeSeconds();
    if (Now - LastFireTime < FireRate)
    {
        return;
    }
    LastFireTime = Now;
    --MagazineAmmo;

    FVector ViewLocation;
    FRotator ViewRotation;
    Controller->GetPlayerViewPoint(ViewLocation, ViewRotation);

    const FVector TraceEnd = ViewLocation + ViewRotation.Vector() * WeaponRange;
    FHitResult Hit;
    FCollisionQueryParams Params(SCENE_QUERY_STAT(PlayerWeaponTrace), true, this);
    Params.AddIgnoredActor(this);

    const bool bHit = GetWorld()->LineTraceSingleByChannel(
        Hit, ViewLocation, TraceEnd, ECC_Visibility, Params);

    const FVector BeamEnd = bHit ? Hit.ImpactPoint : TraceEnd;
    DrawDebugLine(GetWorld(), ViewLocation, BeamEnd, FColor::Orange, false, 0.8f, 0, 1.5f);

    if (bHit && Hit.GetActor())
    {
        UGameplayStatics::ApplyPointDamage(
            Hit.GetActor(), WeaponDamage, ViewRotation.Vector(), Hit,
            Controller, this, UDamageType::StaticClass());
    }
}
