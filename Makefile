.PHONY: install build build-dc1 build-dc2 build-campus build-dt \
       deploy-cvp deploy-cvp-dc1 deploy-cvp-dc2 deploy-cvp-campus \
       deploy-onprem deploy-onprem-dc1 deploy-onprem-dc2 deploy-onprem-campus \
       anta anta-dc1 anta-dc2 anta-campus \
       onboard onboard-prod onboard-dev add-disableaaa-dev \
       lab-setup staging clean

ANSIBLE_PLAYBOOK = ansible-playbook
INVENTORY = -i inventory.yml

# =============================
# Install
# =============================
install:
	pip install -r requirements.txt
	ansible-galaxy collection install -r requirements.yml --force

# =============================
# Build
# =============================
build: build-dc1 build-dc2 build-campus

build-dc1:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/build.yml --limit DC1_FABRIC

build-dc2:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/build.yml --limit DC2_FABRIC

build-campus:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/build.yml --limit CAMPUS_FABRIC

# =============================
# Build Digital Twin
# =============================
build-dt:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/build_dt.yml

# =============================
# Deploy to CVaaS (Production)
# =============================
deploy-cvp: deploy-cvp-dc1 deploy-cvp-dc2 deploy-cvp-campus

deploy-cvp-dc1:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/deploy_cvp.yml --limit DC1_FABRIC

deploy-cvp-dc2:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/deploy_cvp.yml --limit DC2_FABRIC

deploy-cvp-campus:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/deploy_cvp.yml --limit CAMPUS_FABRIC

# =============================
# Deploy to On-Prem CVP (Staging)
# =============================
deploy-onprem: deploy-onprem-dc1 deploy-onprem-dc2 deploy-onprem-campus

deploy-onprem-dc1:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/deploy_onprem.yml --limit DC1_FABRIC

deploy-onprem-dc2:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/deploy_onprem.yml --limit DC2_FABRIC

deploy-onprem-campus:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/deploy_onprem.yml --limit CAMPUS_FABRIC

# =============================
# ANTA Validation
# =============================
anta: anta-dc1 anta-dc2 anta-campus

anta-dc1:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/anta.yml --limit DC1_FABRIC

anta-dc2:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/anta.yml --limit DC2_FABRIC

anta-campus:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/anta.yml --limit CAMPUS_FABRIC

# =============================
# Onboard to CVaaS
# =============================
onboard:
	$(ANSIBLE_PLAYBOOK) $(INVENTORY) playbooks/cvaas_onboard.yml

onboard-prod:
	cp playbooks/cvaas-onboarding-token.tok /tmp/cvaas-token
	$(ANSIBLE_PLAYBOOK) -i onboard-inventory-prod.yml playbooks/cvaas_onboard.yml

onboard-dev:
	$(ANSIBLE_PLAYBOOK) -i onboard-inventory-dev.yml playbooks/cvaas_onboard.yml

# =============================
# Add -disableaaa to dev lab
# =============================
add-disableaaa-dev:
	$(ANSIBLE_PLAYBOOK) -i onboard-inventory-dev.yml playbooks/add_disableaaa.yml

# =============================
# Full Lab Setup (after restart)
# =============================
lab-setup: onboard-prod add-disableaaa-dev
	@echo ""
	@echo "Lab setup complete!"
	@echo "  - Prod devices onboarded to CVaaS"
	@echo "  - Dev devices have -disableaaa"
	@echo ""
	@echo "Next: Start the runner on the AVD jump host"
	@echo "  ssh cvpadmin@<jump-host-ip>"
	@echo "  cd ~/actions-runner && ./run.sh"

# =============================
# Staging (DT build + on-prem deploy + ANTA)
# =============================
staging: build-dt deploy-onprem anta

# =============================
# Clean generated files
# =============================
clean:
	rm -rf intended/configs/* intended/structured_configs/* documentation/*
