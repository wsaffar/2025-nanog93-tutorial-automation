# .phony: gen

FILES=$(wildcard workshop[0-9]*.clab.yml)

clab-install:
	dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
	dnf config-manager --add-repo https://yum.fury.io/netdevops/
	dnf update
	dnf install docker-ce docker-ce-cli containerd.io -y
	dnf install containerlab -y --nogpgcheck
	containerlab version upgrade

gen: clean
	python3 gen-topo.py

deploy: gen
	for name in workshop[0-9]*.clab.yml; do\
		containerlab deploy --reconfigure -t $${name};\
		sleep 10;\
	done

deploy-lab:
	# Usage example: `make deploy-lab num=1`
	containerlab deploy --reconfigure --topo workshop$(num).clab.yml

destroy:
	for name in workshop[0-9]*.clab.yml; do\
		containerlab destroy --cleanup -t $${name};\
	done
	rm -rf $(wildcard clab-automation-workshop-[0-9]*)

destroy-lab:
	containerlab destroy --cleanup --topo workshop$(num).clab.yml

inspect:
	for name in workshop[0-9]*.clab.yml; do\
		containerlab inspect -t $${name};\
	done

inspect-all:
	containerlab inspect --all

docker-stop-all:
	# This allows the destruction of all running docker containers, regardless of if clab topology file exists
	docker stop $$(docker ps -a -q)

docker-remove-all:
	# This allows the removal of all running docker containers, regardless of if clab topology file exists
	docker rm $$(docker ps -a -q)

poetry:
	command -v ~/.local/bin/poetry; \
	if [[ $$? -ne 0 ]]; then \
		echo "Poetry is not currently installed. Installing..."; \
		curl -sSL https://install.python-poetry.org | python3 -; \
	else \
		echo "Hooray! Poetry is installed." && ~/.local/bin/poetry --version; \
	fi

test: poetry
	XRD_LAB_IPS=$$(containerlab inspect --all | grep "cisco" | rev | cut -d ' ' -f8 | rev | sort -V); \
	echo "$${XRD_LAB_IPS}"; \
	if [ -z "$${XRD_LAB_IPS}" ]; then echo "No labs found." && exit 0; fi; \
	cd tester; \
	echo "Installing dependencies..." && ~/.local/bin/poetry install --no-root; \
	XRD_LAB_IPS="$${XRD_LAB_IPS}" ~/.local/bin/poetry run python lab-tester/lab-tester.py

container:
	docker build -t internet2/getting_started -f Containerfile .

clean:
	rm -rf $(FILES)