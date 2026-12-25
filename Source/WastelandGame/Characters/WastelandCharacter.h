#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "WastelandCharacter.generated.h"

class USpringArmComponent;
class UCameraComponent;

UCLASS()
class WASTELANDGAME_API AWastelandCharacter : public ACharacter
{
    GENERATED_BODY()

public:
    AWastelandCharacter();

    UFUNCTION(BlueprintCallable, Category="Combat")
    void ReloadWeapon();

    UFUNCTION(BlueprintPure, Category="Combat")
    int32 GetMagazineAmmo() const { return MagazineAmmo; }

    UFUNCTION(BlueprintPure, Category="Combat")
    int32 GetReserveAmmo() const { return ReserveAmmo; }

protected:
    virtual void BeginPlay() override;
    virtual void SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) override;

    void MoveForward(float Value);
    void MoveRight(float Value);
    void Turn(float Value);
    void LookUp(float Value);
    void StartSprint();
    void StopSprint();
    void StartAim();
    void StopAim();
    void FinishReload();
    void Fire();

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
    TObjectPtr<USpringArmComponent> CameraBoom;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
    TObjectPtr<UCameraComponent> FollowCamera;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Combat")
    float WeaponRange = 12000.0f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Combat")
    float WeaponDamage = 25.0f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Combat")
    float FireRate = 0.18f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Combat")
    int32 MagazineCapacity = 30;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Combat")
    int32 MagazineAmmo = 30;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Combat")
    int32 ReserveAmmo = 90;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Combat")
    float ReloadDuration = 1.8f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Movement")
    float WalkSpeed = 360.0f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Movement")
    float SprintSpeed = 620.0f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Movement")
    float AimWalkSpeed = 220.0f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Camera")
    float AimCameraArmLength = 240.0f;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category="Camera")
    float DefaultCameraArmLength = 360.0f;

    float LastFireTime = -100.0f;
    bool bIsAiming = false;
    bool bIsReloading = false;
    bool bWantsToSprint = false;
    FTimerHandle ReloadTimerHandle;
};
